/**
 * PAGE   : Cart
 * ROUTE  : /cart
 * ACCESS : Public (login is required only at checkout)
 * OWNER  : Shorouk
 */
import { Link } from "react-router-dom";
import { sitePhoto } from "../config/photos.js";
import { useCart } from "../context/CartContext.jsx";
import CartItem from "../components/CartItem.jsx";
import OrderSummary from "../components/OrderSummary.jsx";

export default function Cart() {
  const { items, updateQuantity, removeItem, clearCart } = useCart();

  // Empty cart: friendly message + link to the menu
  if (items.length === 0) {
    return (
      <main id="main">
        <section
          className="page-head"
          style={{ "--photo": `url(${sitePhoto.cartHead})` }}
        >
          <div className="container">
            <p className="tag">Your selection</p>
            <h1>Your cart</h1>
            <p className="lead">
              Review your dishes and quantities before heading to checkout.
            </p>
          </div>
        </section>
        <section className="sec">
          <div className="container">
            <div className="state cart-empty">
              <h2>Your cart is empty</h2>
              <p>Pick a dish from the menu and it will show up here.</p>
              <Link to="/menu" className="btn-solid">
                Browse the menu
              </Link>
            </div>
          </div>
        </section>
      </main>
    );
  }

  return (
    <main id="main">
      <section
        className="page-head"
        style={{ "--photo": `url(${sitePhoto.cartHead})` }}
      >
        <div className="container">
          <p className="tag">Your selection</p>
          <h1>Your cart</h1>
          <p className="lead">
            Review your dishes and quantities before heading to checkout.
          </p>
        </div>
      </section>
      <section className="sec">
        <div className="container cart-layout">
          <ul className="cart-list" aria-label="Items in your cart">
            {items.map((line) => (
              <CartItem
                key={line.lineId}
                line={line}
                onQuantityChange={(quantity) =>
                  updateQuantity(line.lineId, quantity)
                }
                onRemove={() => removeItem(line.lineId)}
              />
            ))}
          </ul>

          <OrderSummary lines={items}>
            <Link to="/checkout" className="btn-solid">
              Proceed to checkout
            </Link>
            <button type="button" className="btn-ghost" onClick={clearCart}>
              Clear cart
            </button>
          </OrderSummary>
        </div>
      </section>
    </main>
  );
}
