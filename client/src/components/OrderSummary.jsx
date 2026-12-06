/**
 * COMPONENT : OrderSummary
 * OWNER     : Shorouk (suggested - change if the team reassigns)
 * PURPOSE   : Totals box used in the cart and checkout.
 * PROPS     : lines (cart lines), showItems? (bool), children? (actions)
 */
import { formatPrice } from "../utils/formatPrice.js";

export default function OrderSummary({
  lines = [],
  showItems = false,
  children,
}) {
  const total = lines.reduce(
    (sum, line) => sum + line.unitPrice * line.quantity,
    0,
  );

  return (
    <aside className="cart-summary" aria-labelledby="cart-summary-title">
      <h2 id="cart-summary-title">Order summary</h2>
      {showItems && (
        <ul className="cart-summary-items">
          {lines.map((line) => (
            <li key={line.lineId}>
              <span>
                {line.quantity} × {line.name} ({line.size})
              </span>
              <span>{formatPrice(line.unitPrice * line.quantity)}</span>
            </li>
          ))}
        </ul>
      )}
      <p className="cart-summary-total">
        <span>Total</span>
        <strong>{formatPrice(total)}</strong>
      </p>
      {children && <div className="cart-summary-actions">{children}</div>}
    </aside>
  );
}
