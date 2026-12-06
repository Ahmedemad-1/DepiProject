// All API calls live in this one file.
// VITE_API_MODE selects json-server or the real FastAPI backend.
const BASE_URL = import.meta.env.VITE_API_URL || "http://localhost:3001";
const REAL_API = import.meta.env.VITE_API_MODE === "real";
const REQUEST_TIMEOUT_MS = 15000;
const TOKEN_KEY = "auth_token";
const USER_KEY = "auth_user";

function getAccessToken() {
  if (!REAL_API) return null;
  try {
    if (!localStorage.getItem(USER_KEY)) {
      localStorage.removeItem(TOKEN_KEY);
      return null;
    }
    return localStorage.getItem(TOKEN_KEY);
  } catch {
    return null;
  }
}

function saveAccessToken(token) {
  if (REAL_API && token) localStorage.setItem(TOKEN_KEY, token);
}

function clearAccessToken() {
  try {
    localStorage.removeItem(TOKEN_KEY);
  } catch {
    // Storage may be unavailable in a restricted browser context.
  }
}

async function request(path, options = {}) {
  const headers = { "Content-Type": "application/json", ...options.headers };
  const token = getAccessToken();
  if (token) headers.Authorization = `Bearer ${token}`;

  const controller = new AbortController();
  let timedOut = false;
  const timeout = setTimeout(() => {
    timedOut = true;
    controller.abort();
  }, REQUEST_TIMEOUT_MS);

  try {
    const res = await fetch(`${BASE_URL}${path}`, {
      ...options,
      headers,
      signal: controller.signal,
    });
    const data = await res.json().catch(() => null);
    if (!res.ok) {
      const detail = Array.isArray(data?.detail)
        ? data.detail.map((item) => item.msg).join("; ")
        : data?.detail;
      const error = new Error(detail || `Request failed: ${res.status}`);
      error.status = res.status;
      throw error;
    }
    return data;
  } catch (error) {
    if (timedOut) {
      throw new Error("The request timed out. Please try again.");
    }
    throw error;
  } finally {
    clearTimeout(timeout);
  }
}

export const getCategories = () => request("/categories");
export const getMenuItems = (query = "") =>
  request(`${REAL_API ? "/menu" : "/menuItems"}${query}`);
export const getMenuItem = (id) =>
  request(`${REAL_API ? "/menu" : "/menuItems"}/${id}`);
export const getSettings = () => request("/settings");

export const login = async (email, password) => {
  if (REAL_API) {
    const data = await request("/auth/login", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    });
    saveAccessToken(data.accessToken);
    return data.user;
  }

  // json-server has no real auth: we look the user up and compare (demo only).
  clearAccessToken();
  const users = await request(`/users?email=${encodeURIComponent(email)}`);
  const user = users[0];
  if (!user || user.password !== password)
    throw new Error("Invalid email or password");
  return user;
};

export const createOrder = (order) => {
  if (REAL_API) {
    const requestBody = {
      pickupTime: order.pickupTime,
      paymentMethod: order.paymentMethod,
      items: (order.items || []).map(
        ({ menuItemId, quantity, size, extras }) => ({
          menuItemId,
          quantity,
          size,
          extras,
        }),
      ),
    };
    return request("/orders", {
      method: "POST",
      body: JSON.stringify(requestBody),
    });
  }
  const { items = [], ...mockOrder } = order;
  return request("/orders", {
    method: "POST",
    body: JSON.stringify(mockOrder),
  }).then(async (savedOrder) => {
    await Promise.all(
      items.map((item) => createOrderItem({ ...item, orderId: savedOrder.id })),
    );
    return savedOrder;
  });
};
export const createOrderItem = (item) => {
  if (REAL_API)
    return Promise.reject(
      new Error("Send order items together through createOrder"),
    );
  return request("/orderItems", { method: "POST", body: JSON.stringify(item) });
};
export const getMyOrders = (userId) =>
  request(REAL_API ? "/orders" : `/orders?userId=${userId}`);

export const createReservation = (reservation) =>
  request("/reservations", {
    method: "POST",
    body: JSON.stringify(reservation),
  });
export const getMyReservations = (userId) =>
  request(REAL_API ? "/reservations" : `/reservations?userId=${userId}`);

// ---- more functions needed by the pages -----------------------------------

export const emailExists = async (email) => {
  if (REAL_API) return false;
  const users = await request(`/users?email=${encodeURIComponent(email)}`);
  return users.length > 0;
};
export const register = async (user) => {
  if (REAL_API) {
    const data = await request("/auth/register", {
      method: "POST",
      body: JSON.stringify(user),
    });
    saveAccessToken(data.accessToken);
    return data.user;
  }
  clearAccessToken();
  return request("/users", {
    method: "POST",
    body: JSON.stringify({ ...user, role: "customer" }),
  });
};

export const getOrder = (id) => request(`/orders/${id}`);
export const getOrderItems = async (orderId) => {
  if (REAL_API) {
    const order = await request(`/orders/${orderId}`);
    return order.items;
  }
  return request(`/orderItems?orderId=${orderId}`);
};
export const getAllOrders = () =>
  request(REAL_API ? "/orders" : "/orders?_sort=createdAt&_order=desc");
export const updateOrder = (id, patch) =>
  request(REAL_API ? `/orders/${id}/status` : `/orders/${id}`, {
    method: "PATCH",
    body: JSON.stringify(patch),
  });

export const getAllReservations = () =>
  request(REAL_API ? "/reservations" : "/reservations?_sort=date&_order=asc");
export const updateReservation = (id, patch) =>
  request(`/reservations/${id}`, {
    method: "PATCH",
    body: JSON.stringify(patch),
  });

// Admin: manage the menu
export const createMenuItem = (item) =>
  request(REAL_API ? "/menu" : "/menuItems", {
    method: "POST",
    body: JSON.stringify(item),
  });
export const updateMenuItem = (id, patch) =>
  request(`${REAL_API ? "/menu" : "/menuItems"}/${id}`, {
    method: "PATCH",
    body: JSON.stringify(patch),
  });
export const deleteMenuItem = (id) =>
  request(`${REAL_API ? "/menu" : "/menuItems"}/${id}`, { method: "DELETE" });

// Contact form (Contact page). This is an EXTERNAL service (Web3forms), not the
// restaurant API. The access key was supplied by the Velora author; set your own in
// client/.env as VITE_WEB3FORMS_KEY (see .env.example) before going live.
const WEB3FORMS_ENDPOINT = "https://api.web3forms.com/submit";
const WEB3FORMS_KEY =
  import.meta.env.VITE_WEB3FORMS_KEY || "f4a51210-dfa6-4a3a-b1b3-cb846073952b";
const CONTACT_TIMEOUT_MS = 15000;

export async function sendContactMessage({
  name,
  email,
  phone,
  topic,
  message,
}) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), CONTACT_TIMEOUT_MS);
  try {
    const res = await fetch(WEB3FORMS_ENDPOINT, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Accept: "application/json",
      },
      body: JSON.stringify({
        access_key: WEB3FORMS_KEY,
        subject: `New message from the website: ${topic}`,
        name,
        email,
        phone: phone || "Not given",
        topic,
        message,
      }),
      signal: controller.signal,
    });
    const data = await res.json().catch(() => null);
    if (!res.ok || !data?.success)
      throw new Error(
        data?.message ||
          data?.body?.message ||
          `Web3Forms answered with status ${res.status}`,
      );
    return data;
  } finally {
    clearTimeout(timer);
  }
}
