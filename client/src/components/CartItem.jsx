/**
 * COMPONENT : CartItem
 * OWNER     : Shorouk (suggested - change if the team reassigns)
 * PURPOSE   : One line in the cart.
 * PROPS     : line (cart line object), onQuantityChange(n), onRemove()
 * NOTES     : Show image, name, size, extras, unit price, quantity controls, line total.
 */
import { Minus, Plus, Trash2 } from "lucide-react";
import { formatPrice } from "../utils/formatPrice.js";
import Img from "./Img.jsx";

export default function CartItem({ line, onQuantityChange, onRemove }) {
  return (
    <li className="cart-line">
      <Img className="cart-line-image" src={line.image} alt={line.name} />

      <div className="cart-line-content">
        <h2>{line.name}</h2>
        <p>Size: {line.size}</p>
        {line.extras?.length > 0 && (
          <p>Extras: {line.extras.map((extra) => extra.name).join(", ")}</p>
        )}
        <div className="cart-line-quantity">
          <button
            type="button"
            className="btn-ghost sm"
            aria-label={`Decrease quantity of ${line.name}`}
            onClick={() => onQuantityChange(line.quantity - 1)}
          >
            <Minus size={16} aria-hidden="true" />
          </button>
          <span aria-live="polite">{line.quantity}</span>
          <button
            type="button"
            className="btn-ghost sm"
            aria-label={`Increase quantity of ${line.name}`}
            onClick={() => onQuantityChange(line.quantity + 1)}
          >
            <Plus size={16} aria-hidden="true" />
          </button>
        </div>
      </div>

      <div className="cart-line-actions">
        <strong>{formatPrice(line.unitPrice * line.quantity)}</strong>
        <button
          type="button"
          className="btn-ghost sm"
          aria-label={`Remove ${line.name}`}
          onClick={onRemove}
        >
          <Trash2 size={16} aria-hidden="true" />
        </button>
      </div>
    </li>
  );
}
