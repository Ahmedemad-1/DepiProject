/**
 * PAGE   : Orders
 * ROUTE  : /orders
 * ACCESS : Customer (login required)
 * OWNER  : Shorouk
 */
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { useAuth } from "../context/AuthContext.jsx";
import { formatPrice } from "../utils/formatPrice.js";
import { getMyOrders } from "../services/api.js";

const STATUS_LABELS = {
  received: "Received",
  preparing: "Preparing",
  ready: "Ready",
  picked_up: "Picked up",
  cancelled: "Cancelled",
};

function formatDate(value) {
  const d = new Date(value);
  if (Number.isNaN(d.getTime())) return value;
  return d.toLocaleString("en-GB", {
    day: "numeric",
    month: "short",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  });
}

/* ---------- StatusBadge ---------- */
function StatusBadge({ status }) {
  return (
    <span className={`orders-badge orders-badge--${status}`}>
      {STATUS_LABELS[status] ?? status}
    </span>
  );
}

/* ---------- OrderCard ---------- */
function OrderCard({ order }) {
  return (
    <li className="orders-card">
      <div className="orders-card-main">
        <h2 className="orders-card-title">Order #{order.id}</h2>
        <p className="orders-card-meta">{formatDate(order.createdAt)}</p>
      </div>

      <div className="orders-card-side">
        <StatusBadge status={order.status} />
        <strong>{formatPrice(order.total)}</strong>
      </div>

      <Link to={`/orders/${order.id}`} className="btn-ghost orders-card-link">
        View details
      </Link>
    </li>
  );
}

export default function Orders() {
  const { user } = useAuth();

  const [orders, setOrders] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  // Load the logged-in user's orders
  useEffect(() => {
    if (!user) return undefined;

    let cancelled = false;
    getMyOrders(user.id)
      .then((data) => {
        if (cancelled) return;
        // Rule: a customer must only see their own orders
        const mine = data.filter((order) => order.userId === user.id);
        // Newest first
        mine.sort((a, b) => new Date(b.createdAt) - new Date(a.createdAt));
        setOrders(mine);
        setError("");
      })
      .catch(() => {
        if (!cancelled) setError("We could not load your orders.");
      })
      .finally(() => {
        if (!cancelled) setLoading(false);
      });

    return () => {
      cancelled = true;
    };
  }, [user]);

  /* ---------- states ---------- */
  if (!user) {
    return (
      <main id="main">
        <section className="sec">
          <div className="state">
            <h1>Please log in</h1>
            <p>Log in to see your orders.</p>
            <Link to="/login" className="btn-solid">
              Log in
            </Link>
          </div>
        </section>
      </main>
    );
  }

  if (loading) {
    return (
      <main id="main">
        <section className="sec">
          <div className="state">Loading your orders...</div>
        </section>
      </main>
    );
  }

  if (error) {
    return (
      <main id="main">
        <section className="sec">
          <div className="state">
            <h1>Something went wrong</h1>
            <p>{error}</p>
          </div>
        </section>
      </main>
    );
  }

  // Empty state with a link to the menu
  if (orders.length === 0) {
    return (
      <main id="main">
        <section className="sec">
          <div className="state orders-empty">
            <h1>No orders yet</h1>
            <p>When you place an order, it will show up here.</p>
            <Link to="/menu" className="btn-solid">
              Browse the menu
            </Link>
          </div>
        </section>
      </main>
    );
  }

  /* ---------- the page ---------- */
  return (
    <main id="main">
      <section className="sec">
        <div className="page-head">
          <h1>My orders</h1>
        </div>

        <ul className="orders-list">
          {orders.map((order) => (
            <OrderCard key={order.id} order={order} />
          ))}
        </ul>
      </section>
    </main>
  );
}
