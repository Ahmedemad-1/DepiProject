/**
 * PAGE   : OrderTracking
 * ROUTE  : /orders/:id
 * ACCESS : Customer (login required)
 * OWNER  : Shorouk
 */
import { useCallback, useEffect, useState } from "react";
import { Link, useLocation, useParams } from "react-router-dom";
import { sitePhoto } from "../config/photos.js";
import { useAuth } from "../context/AuthContext.jsx";
import { formatPrice } from "../utils/formatPrice.js";
import { getOrder, getOrderItems, updateOrder } from "../services/api.js";
import StatusStepper from "../components/StatusStepper.jsx";
import Loader from "../components/Loader.jsx";
import ErrorMessage from "../components/ErrorMessage.jsx";

const PAYMENT_LABELS = {
  cash: "Cash on pickup",
  card: "Card (demo)",
  card_demo: "Card (demo)",
};

function OrderTrackingHeader({ title = "Order status" }) {
  return (
    <section
      className="page-head"
      style={{ "--photo": `url(${sitePhoto.ordersHead})` }}
    >
      <div className="container">
        <p className="tag">Live order status</p>
        <h1>{title}</h1>
        <p className="lead">Follow your kitchen progress in real time.</p>
      </div>
    </section>
  );
}

const REFRESH_MS = 30000; // auto-refresh every 30 seconds

function formatPickup(value) {
  const d = new Date(value);
  if (Number.isNaN(d.getTime())) return value;
  return d.toLocaleString("en-GB", {
    day: "numeric",
    month: "short",
    hour: "2-digit",
    minute: "2-digit",
  });
}

export default function OrderTracking() {
  const { id } = useParams();
  const { user } = useAuth();
  const location = useLocation();

  // Set by Checkout right after the order is placed
  const justPlaced = location.state?.justPlaced === true;

  const [order, setOrder] = useState(null);
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [cancelling, setCancelling] = useState(false);
  const [actionError, setActionError] = useState("");

  // Load the order and its items
  const load = useCallback(async () => {
    try {
      const [orderData, itemsData] = await Promise.all([
        getOrder(id),
        getOrderItems(id),
      ]);
      setOrder(orderData);
      setItems(itemsData);
      setError("");
    } catch {
      setError("We could not find this order.");
    } finally {
      setLoading(false);
    }
  }, [id]);

  // Load once, then refresh every 30 seconds (cleanup stops the timer)
  useEffect(() => {
    load();
    const timer = setInterval(load, REFRESH_MS);
    return () => clearInterval(timer);
  }, [load]);

  // Cancel is allowed only while the status is still 'received'
  async function handleCancel() {
    if (!window.confirm("Do you want to cancel this order?")) return;

    setCancelling(true);
    setActionError("");
    try {
      // Check the latest status first, the kitchen may have started already
      const latest = await getOrder(id);
      if (latest.status !== "received") {
        setOrder(latest);
        setActionError(
          "Sorry, we already started preparing this order, so it can no longer be cancelled.",
        );
        return;
      }
      const updated = await updateOrder(id, { status: "cancelled" });
      setOrder(updated);
    } catch {
      setActionError("Could not cancel the order. Please try again.");
    } finally {
      setCancelling(false);
    }
  }

  /* ---------- states: loading / not found / no access ---------- */
  if (loading) {
    return (
      <main id="main">
        <OrderTrackingHeader />
        <section className="sec">
          <div className="container">
            <Loader label="Loading your order" />
          </div>
        </section>
      </main>
    );
  }

  if (error || !order) {
    return (
      <main id="main">
        <OrderTrackingHeader />
        <section className="sec">
          <div className="container">
            <div className="state">
              <ErrorMessage message={error || "We could not find this order."} />
              <Link to="/orders" className="btn-solid">
                Back to my orders
              </Link>
            </div>
          </div>
        </section>
      </main>
    );
  }

  // Rule: only the owner of the order (or an admin) may view it
  const allowed = user && (user.role === "admin" || order.userId === user.id);
  if (!allowed) {
    return (
      <main id="main">
        <OrderTrackingHeader />
        <section className="sec">
          <div className="container">
            <div className="state">
              <h2>No access</h2>
              <p>You can only view your own orders.</p>
              <Link to="/" className="btn-solid">
                Back to home
              </Link>
            </div>
          </div>
        </section>
      </main>
    );
  }

  /* ---------- the page ---------- */
  return (
    <main id="main">
      <OrderTrackingHeader title={`Order #${order.id}`} />
      <section className="sec">
        <div className="container">
          <div className="track-layout">
          {justPlaced && (
            <p className="track-banner" role="status">
              Thank you! Your order has been placed.
            </p>
          )}

          <StatusStepper status={order.status} />

          <p className="track-note">
            This page updates automatically every 30 seconds.
          </p>

          {/* ---- Details ---- */}
          <div className="track-card">
            <p className="track-row">
              <span>Pickup time</span>
              <strong>{formatPickup(order.pickupTime)}</strong>
            </p>
            <p className="track-row">
              <span>Payment</span>
              <strong>
                {PAYMENT_LABELS[order.paymentMethod] ?? order.paymentMethod}
              </strong>
            </p>
          </div>

          {/* ---- Items ---- */}
          <div className="track-card">
            <h2 className="track-title">Your items</h2>
            <ul className="track-items">
              {items.map((item) => (
                <li key={item.id} className="track-item">
                  <div>
                    <p className="track-item-name">
                      {item.quantity} x {item.name}
                    </p>
                    {item.size && (
                      <p className="track-item-meta">Size: {item.size}</p>
                    )}
                    {item.extras?.length > 0 && (
                      <p className="track-item-meta">
                        Extras: {item.extras.join(", ")}
                      </p>
                    )}
                  </div>
                  <span>{formatPrice(item.price * item.quantity)}</span>
                </li>
              ))}
            </ul>
            <p className="track-row track-total">
              <span>Total</span>
              <strong>{formatPrice(order.total)}</strong>
            </p>
          </div>

          {actionError && (
            <p className="track-error" role="alert">
              {actionError}
            </p>
          )}

          <div className="track-actions">
            {/* Cancel button: visible only while the status is 'received' */}
            {order.status === "received" && (
              <button
                type="button"
                className="btn-ghost"
                onClick={handleCancel}
                disabled={cancelling}
              >
                {cancelling ? "Cancelling..." : "Cancel order"}
              </button>
            )}

            <Link to="/orders" className="btn-ghost">
              Back to my orders
            </Link>
          </div>
        </div>
        </div>
      </section>
    </main>
  );
}
