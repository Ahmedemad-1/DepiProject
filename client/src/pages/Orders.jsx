/**
 * PAGE   : Orders
 * ROUTE  : /orders
 * ACCESS : Customer (login required)
 * OWNER  : Shorouk
 */
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { sitePhoto } from "../config/photos.js";
import { useAuth } from "../context/AuthContext.jsx";
import { getMyOrders } from "../services/api.js";
import OrderCard from "../components/OrderCard.jsx";
import Loader from "../components/Loader.jsx";
import ErrorMessage from "../components/ErrorMessage.jsx";

function OrdersHeader() {
  return (
    <section
      className="page-head"
      style={{ "--photo": `url(${sitePhoto.ordersHead})` }}
    >
      <div className="container">
        <p className="tag">Order history</p>
        <h1>My orders</h1>
        <p className="lead">
          Track active pickup orders and revisit past meals.
        </p>
      </div>
    </section>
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
        <OrdersHeader />
        <section className="sec">
          <div className="container">
            <div className="state">
              <h2>Please log in</h2>
              <p>Log in to see your orders.</p>
              <Link to="/login" className="btn-solid">
                Log in
              </Link>
            </div>
          </div>
        </section>
      </main>
    );
  }

  if (loading) {
    return (
      <main id="main">
        <OrdersHeader />
        <section className="sec">
          <div className="container">
            <Loader label="Loading your orders" />
          </div>
        </section>
      </main>
    );
  }

  if (error) {
    return (
      <main id="main">
        <OrdersHeader />
        <section className="sec">
          <div className="container">
            <ErrorMessage message={error} />
          </div>
        </section>
      </main>
    );
  }

  // Empty state with a link to the menu
  if (orders.length === 0) {
    return (
      <main id="main">
        <OrdersHeader />
        <section className="sec">
          <div className="container">
            <div className="state orders-empty">
              <h2>No orders yet</h2>
              <p>When you place an order, it will show up here.</p>
              <Link to="/menu" className="btn-solid">
                Browse the menu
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
      <OrdersHeader />
      <section className="sec">
        <div className="container">
          <div className="orders-toolbar">
            <p className="orders-count">
              {orders.length} {orders.length === 1 ? "order" : "orders"}
            </p>
            <Link to="/menu" className="btn-ghost sm">
              Order again
            </Link>
          </div>
          <ul className="orders-list">
            {orders.map((order) => (
              <OrderCard key={order.id} order={order} />
            ))}
          </ul>
        </div>
      </section>
    </main>
  );
}
