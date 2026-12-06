/**
 * PAGE   : Profile
 * ROUTE  : /profile
 * ACCESS : Customer (login required)
 * OWNER  : Heba Talaat (suggested - change if the team reassigns)
 *
 * WHAT TO BUILD
 *  - User info (name, email, phone) and a Logout button
 *  - My reservations list with StatusBadge; allow cancelling a pending reservation
 *  - Link to /orders
 *
 * DATA / API  (functions live in src/services/api.js)
 *  - useAuth(), getMyReservations(userId), updateReservation(id, { status: 'cancelled' })
 *
 * RULES  (full list: CLAUDE.md section 10)
 *  - A customer must only see their own data
 *
 * STYLE  : Velora design. This page owns its <main id="main"> element.
 */
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { sitePhoto } from "../config/photos.js";
import { useAuth } from "../context/AuthContext.jsx";
import { getMyReservations, updateReservation } from "../services/api.js";
import StatusBadge from "../components/StatusBadge.jsx";
import ConfirmModal from "../components/ConfirmModal.jsx";
import Loader from "../components/Loader.jsx";
import ErrorMessage from "../components/ErrorMessage.jsx";

export default function Profile() {
  const { user, logout } = useAuth();
  const [reservations, setReservations] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [cancelId, setCancelId] = useState(null);
  const [cancelling, setCancelling] = useState(false);

  async function loadReservations() {
    setLoading(true);
    setError("");
    try {
      const data = await getMyReservations(user.id);
      setReservations(data.filter((item) => item.userId === user.id));
    } catch {
      setError("We could not load your reservations. Please try again.");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    let active = true;
    getMyReservations(user.id)
      .then((data) => {
        if (active)
          setReservations(data.filter((item) => item.userId === user.id));
      })
      .catch(() => {
        if (active)
          setError("We could not load your reservations. Please try again.");
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, [user.id]);

  async function handleCancel() {
    if (!cancelId) return;
    setCancelling(true);
    setError("");
    try {
      await updateReservation(cancelId, { status: "cancelled" });
      setReservations((current) =>
        current.map((item) =>
          item.id === cancelId ? { ...item, status: "cancelled" } : item,
        ),
      );
      setCancelId(null);
    } catch {
      setError("We could not cancel that reservation. Refresh and try again.");
      setCancelId(null);
    } finally {
      setCancelling(false);
    }
  }

  return (
    <main id="main">
      <section
        className="page-head"
        style={{ "--photo": `url(${sitePhoto.profileHead})` }}
      >
        <div className="container">
          <p className="tag">Account</p>
          <h1>Your profile</h1>
          <p className="lead">Manage your account details and table reservations.</p>
        </div>
      </section>
      <section className="sec">
        <div className="container">
          <div className="row g-4">
            <div className="col-lg-5">
              <section
                className="border rounded p-4 h-100"
                aria-labelledby="profile-details-title"
              >
                <h2 id="profile-details-title" className="h4">
                  Your details
                </h2>
                <dl className="mb-4">
                  <dt>Name</dt>
                  <dd>{user.name}</dd>
                  <dt>Email</dt>
                  <dd>{user.email}</dd>
                  <dt>Phone</dt>
                  <dd>{user.phone || "No phone number saved"}</dd>
                </dl>
                <div className="d-flex flex-wrap gap-2">
                  <Link to="/orders" className="btn-solid sm">
                    My orders
                  </Link>
                  <button
                    type="button"
                    className="btn-ghost sm"
                    onClick={logout}
                  >
                    Log out
                  </button>
                </div>
              </section>
            </div>
            <div className="col-lg-7">
              <section
                className="border rounded p-4"
                aria-labelledby="profile-reservations-title"
              >
                <h2 id="profile-reservations-title" className="h4">
                  Your reservations
                </h2>
                {error && (
                  <ErrorMessage message={error} onRetry={loadReservations} />
                )}
                {loading ? (
                  <Loader label="Loading your reservations" />
                ) : reservations.length === 0 ? (
                  <div className="state">
                    <p>You have no reservations yet.</p>
                    <Link to="/reservation" className="btn-ghost sm">
                      Book a table
                    </Link>
                  </div>
                ) : (
                  <ul className="list-unstyled d-grid gap-3 mb-0">
                    {reservations.map((item) => (
                      <li className="border rounded p-3" key={item.id}>
                        <div className="d-flex flex-wrap justify-content-between align-items-start gap-2">
                          <div>
                            <h3 className="h5 mb-1">
                              {item.date} at {item.time}
                            </h3>
                            <p className="mb-2">Party of {item.partySize}</p>
                            {item.note && (
                              <p className="text-body-secondary mb-2">
                                {item.note}
                              </p>
                            )}
                          </div>
                          <StatusBadge status={item.status} />
                        </div>
                        {item.status === "pending" && (
                          <button
                            type="button"
                            className="btn-ghost sm mt-2"
                            onClick={() => setCancelId(item.id)}
                          >
                            Cancel reservation
                          </button>
                        )}
                      </li>
                    ))}
                  </ul>
                )}
              </section>
            </div>
          </div>
        </div>
      </section>
      <ConfirmModal
        show={cancelId !== null}
        title="Cancel this reservation?"
        message="This reservation will be marked as cancelled."
        confirmLabel="Cancel reservation"
        busy={cancelling}
        onConfirm={handleCancel}
        onCancel={() => setCancelId(null)}
      />
    </main>
  );
}
