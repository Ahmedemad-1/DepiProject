# User Stories and Use Cases

| # | Story | Acceptance Criteria |
|---|---|---|
| US1 | As a visitor/customer, I want to filter the menu by category, price, and vegetarian flag so I find dishes faster. | Given `/menu`, when selecting a category tab, price band, search query, or Vegetarian toggle, only matching dishes appear and the dish count updates (`T1`, `T2`). |
| US2 | As a customer, I want to choose a dish's size and extras so I order it my way. | Given `/menu/:id`, when choosing `Small` (`0.7×`), `Medium` (`1×`), or `Large` (`1.2×`) and optional extras, the displayed unit price updates accurately and adds that configuration to the cart (`T3`). |
| US3 | As a customer, I want my cart saved after refreshing the page. | Given items in `/cart`, when refreshing the browser, all dishes, sizes, extras, quantities, and totals remain intact via `localStorage` (`T4`). |
| US4 | As a customer, I want to choose a pickup time and payment method at checkout. | Given `/checkout` while signed in, past/out-of-hours times are rejected, cards ending in `0000` show `"Your card was declined"`, and valid submissions create a `received` order (`T5`, `T6`). |
| US5 | As a customer, I want to follow my order status live. | Given `/orders/:id`, the 4-step `StatusStepper` displays `Received → Preparing → Ready → Picked up`, auto-refreshes every 30s, and permits cancellation only while `received` (`T8`). |
| US6 | As a customer, I want to reserve a table for a date, time, and party size. | Given `/reservation`, past dates and party sizes outside `1–10` are prevented, duplicate pending slots return `409`, and valid requests appear on `/profile` (`T7`). |
| US7 | As an admin, I want to add, edit, and toggle dish availability. | Given `/admin/menu`, admins can create, update, or delete dishes and control `isAvailable`, while customers receive `403` on menu write endpoints. |
| US8 | As an admin, I want to view pickup orders and advance their status. | Given `/admin/orders`, advancing an order updates its state (`received -> preparing -> ready -> picked_up`) and reflects immediately on the customer's tracking page (`T8`, `T12`). |
| US9 | As an admin, I want to confirm or cancel customer reservations. | Given `/admin/reservations`, admins can filter reservations and confirm or cancel pending requests. |

## Use Case Descriptions

### UC1: Place a Pickup Order
- **Actor:** Customer (authenticated)
- **Preconditions:** Cart contains at least one available dish; user is signed in (`JWT` token or mock user session).
- **Main Steps:** Open `/checkout` → choose `As soon as possible` or valid opening-hours pickup time → select `Cash on pickup` or `Card (demo)` → click `Place order` → FastAPI computes unit prices and total from DB → creates `orders` and `order_items` → clears cart and redirects to `/orders/:id`.
- **Alternative / Error Flows:** Unauthenticated user is redirected to `/login`; demo card ending in `0000` is rejected client-side without calling the API; past/out-of-hours pickup time or unavailable dish returns `400`/`409`.
- **Result:** Order saved with `received` status and live tracking active.

### UC2: Request a Table Reservation
- **Actor:** Customer (authenticated)
- **Preconditions:** User is signed in.
- **Main Steps:** Open `/reservation` → select today or future date, opening-hours time (`08:00–23:59`), party size (`1–10`), phone, and optional note → submit → `POST /reservations` saves booking as `pending`.
- **Alternative / Error Flows:** Past date shows `"Choose today or a future date."`; duplicate pending booking for the same date/time returns `409`.
- **Result:** Reservation appears under `Your reservations` in `/profile`.

### UC3: Admin Order & Menu Operations
- **Actor:** Admin (`role = "admin"`)
- **Preconditions:** Signed in as admin (`admin@restaurant.test`).
- **Main Steps:** Open `/admin` dashboard KPIs → navigate to `/admin/menu` to add/edit/toggle dishes, `/admin/orders` to advance order statuses, or `/admin/reservations` to confirm/cancel table requests.
- **Alternative / Error Flows:** Non-admin users navigating to `/admin*` are redirected by `ProtectedRoute`; non-admin API calls receive `403 Forbidden`.
- **Result:** Updated menu availability, order statuses, and reservation confirmations are immediately visible to customers.
