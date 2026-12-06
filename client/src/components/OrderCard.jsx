/**
 * COMPONENT : OrderCard
 * OWNER     : Shorouk (suggested - change if the team reassigns)
 * PURPOSE   : Card for one order in the 'My orders' list.
 * PROPS     : order (an orders object)
 * NOTES     : Order number, date, total, StatusBadge, link to /orders/:id.
 *
 * STYLE     : Velora design (rules: docs/design/ui-guidelines.md). Reuse Velora's classes from
 *             src/styles; new CSS goes in src/styles/app.css with NEW class names.
 *
 * HOW TO FINISH: paste your code below and delete the PLACEHOLDER lines.
 * Keep the default export and the file name.
 */
import { Link } from "react-router-dom";
import { ArrowRight, Clock, CreditCard } from "lucide-react";
import { formatPrice } from "../utils/formatPrice.js";
import StatusBadge from "./StatusBadge.jsx";

const PAYMENT_LABELS = {
  cash: "Cash on pickup",
  card: "Card (demo)",
  card_demo: "Card (demo)",
};

function formatDate(value) {
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return value;
  return date.toLocaleString("en-GB", {
    day: "numeric",
    month: "short",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  });
}

function summarizeItems(items) {
  if (!Array.isArray(items) || items.length === 0) return "";
  const totalQty = items.reduce((sum, item) => sum + (item.quantity || 1), 0);
  const preview = items
    .slice(0, 2)
    .map((item) => `${item.quantity} × ${item.name}`)
    .join(", ");
  const extraCount = items.length > 2 ? ` +${items.length - 2} more` : "";
  return `${totalQty} ${totalQty === 1 ? "item" : "items"} · ${preview}${extraCount}`;
}

export default function OrderCard({ order }) {
  const itemSummary = summarizeItems(order.items);
  const paymentLabel =
    PAYMENT_LABELS[order.paymentMethod] ?? order.paymentMethod;

  return (
    <li className="orders-card">
      <div className="orders-card-top">
        <div className="orders-card-main">
          <p className="orders-card-kicker">Placed {formatDate(order.createdAt)}</p>
          <h2 className="orders-card-title">Order #{order.id}</h2>
          {itemSummary && <p className="orders-card-items">{itemSummary}</p>}
        </div>
        <div className="orders-card-side">
          <StatusBadge status={order.status} />
          <strong>{formatPrice(order.total)}</strong>
        </div>
      </div>

      <div className="orders-card-footer">
        <div className="orders-card-details">
          {order.pickupTime && (
            <span>
              <Clock size={14} aria-hidden="true" />
              Pickup {formatDate(order.pickupTime)}
            </span>
          )}
          {paymentLabel && (
            <span>
              <CreditCard size={14} aria-hidden="true" />
              {paymentLabel}
            </span>
          )}
        </div>
        <Link to={`/orders/${order.id}`} className="btn-ghost sm orders-card-link">
          View details
          <ArrowRight size={14} className="arrow" aria-hidden="true" />
        </Link>
      </div>
    </li>
  );
}
