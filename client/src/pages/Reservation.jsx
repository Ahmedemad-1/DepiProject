/**
 * PAGE   : Reservation
 * ROUTE  : /reservation
 * ACCESS : Customer (login required)
 * OWNER  : Heba Talaat (suggested - change if the team reassigns)
 *
 * WHAT TO BUILD
 *  - Form: date, time, party size (1-10), phone, note
 *  - Validation: date not in the past, time inside opening hours, party size 1-10, phone format 01XXXXXXXXX
 *  - Block a second pending reservation for the same user at the same date and time
 *  - On success show 'Reservation received - status: pending'
 *
 * DATA / API  (functions live in src/services/api.js)
 *  - getSettings(), getMyReservations(userId), createReservation(reservation)
 *
 * RULES  (full list: CLAUDE.md section 10)
 *  - New reservations always start with status 'pending'
 *  - Show clear error messages next to each field
 *
 * STYLE  : Velora design. This page owns its <main id="main"> element.
 */
import { useEffect, useState } from "react";
import { sitePhoto } from "../config/photos.js";
import { useAuth } from "../context/AuthContext.jsx";
import {
  createReservation,
  getMyReservations,
  getSettings,
} from "../services/api.js";
import { isValidPhone } from "../utils/validators.js";
import FormInput from "../components/FormInput.jsx";
import Loader from "../components/Loader.jsx";
import ErrorMessage from "../components/ErrorMessage.jsx";

function localDateString() {
  const now = new Date();
  const offset = now.getTimezoneOffset() * 60000;
  return new Date(now.getTime() - offset).toISOString().slice(0, 10);
}

function localTimeString() {
  const now = new Date();
  return `${String(now.getHours()).padStart(2, "0")}:${String(
    now.getMinutes(),
  ).padStart(2, "0")}`;
}

export default function Reservation() {
  const { user } = useAuth();
  const [openingHours, setOpeningHours] = useState(null);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState("");
  const [date, setDate] = useState("");
  const [time, setTime] = useState("");
  const [partySize, setPartySize] = useState("2");
  const [phone, setPhone] = useState(user?.phone ?? "");
  const [note, setNote] = useState("");
  const [errors, setErrors] = useState({});
  const [message, setMessage] = useState("");
  const [saving, setSaving] = useState(false);

  async function loadSettings() {
    setLoading(true);
    setLoadError("");
    try {
      const settings = await getSettings();
      setOpeningHours(settings.openingHours);
    } catch {
      setLoadError("We could not load the opening hours. Please try again.");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadSettings();
  }, []);

  function validate() {
    const nextErrors = {};
    if (!date) nextErrors.date = "Choose a reservation date.";
    else if (date < localDateString())
      nextErrors.date = "Choose today or a future date.";

    if (!time) nextErrors.time = "Choose a reservation time.";
    else if (
      openingHours &&
      (time < openingHours.open || time > openingHours.close)
    ) {
      nextErrors.time = `Choose a time between ${openingHours.open} and ${openingHours.close}.`;
    } else if (date === localDateString() && time < localTimeString())
      nextErrors.time = "Choose a future time for a reservation today.";

    const size = Number(partySize);
    if (!Number.isInteger(size) || size < 1 || size > 10)
      nextErrors.partySize = "Party size must be between 1 and 10.";
    if (!isValidPhone(phone))
      nextErrors.phone = "Enter an Egyptian mobile number (01XXXXXXXXX).";
    return nextErrors;
  }

  async function handleSubmit(event) {
    event.preventDefault();
    setMessage("");
    const nextErrors = validate();
    if (!openingHours) {
      setLoadError("Opening hours are unavailable. Try loading them again.");
      return;
    }
    if (Object.keys(nextErrors).length > 0) {
      setErrors(nextErrors);
      return;
    }
    if (!user) {
      setErrors({ form: "Log in to make a reservation." });
      return;
    }

    setErrors({});
    setSaving(true);
    try {
      const reservations = await getMyReservations(user.id);
      const duplicate = reservations.some(
        (reservation) =>
          reservation.userId === user.id &&
          reservation.date === date &&
          reservation.time === time &&
          reservation.status === "pending",
      );
      if (duplicate) {
        setErrors({
          time: "You already have a pending reservation for this date and time.",
        });
        return;
      }

      await createReservation({
        userId: user.id,
        date,
        time,
        partySize: Number(partySize),
        phone,
        note: note.trim(),
        status: "pending",
      });
      setMessage("Reservation received. Your status is pending.");
      setDate("");
      setTime("");
      setPartySize("2");
      setNote("");
    } catch (error) {
      if (error.status === 409) {
        setErrors({
          time: "You already have a pending reservation for this date and time.",
        });
      } else {
        setErrors({
          form: "We could not send your reservation. Please try again.",
        });
      }
    } finally {
      setSaving(false);
    }
  }

  return (
    <main id="main">
      <section
        className="page-head"
        style={{ "--photo": `url(${sitePhoto.reservationHead})` }}
      >
        <div className="container">
          <p className="tag">Dining room</p>
          <h1>Book a table</h1>
          <p className="lead">Choose a date and time for your reservation.</p>
        </div>
      </section>
      <section className="sec">
        <div className="container">
          {loading ? (
            <Loader label="Loading reservation details" />
          ) : loadError ? (
            <ErrorMessage message={loadError} onRetry={loadSettings} />
          ) : (
            <form
              className="reservation-form"
              onSubmit={handleSubmit}
              noValidate
            >
              <p className="form-hint">
                Opening hours: {openingHours.open}–{openingHours.close}. Party
                size: 1–10.
              </p>
              {message && (
                <p className="form-success" role="status">
                  {message}
                </p>
              )}
              {errors.form && (
                <p className="form-error" role="alert">
                  {errors.form}
                </p>
              )}
              <FormInput
                id="reservation-date"
                name="date"
                label="Date"
                type="date"
                min={localDateString()}
                value={date}
                onChange={(event) => setDate(event.target.value)}
                error={errors.date}
              />
              <FormInput
                id="reservation-time"
                name="time"
                label="Time"
                type="time"
                min={
                  date === localDateString() &&
                  localTimeString() > openingHours.open
                    ? localTimeString()
                    : openingHours.open
                }
                max={openingHours.close}
                value={time}
                onChange={(event) => setTime(event.target.value)}
                error={errors.time}
              />
              <div className="field">
                <label htmlFor="reservation-party-size">Party size</label>
                <select
                  id="reservation-party-size"
                  className="form-control"
                  value={partySize}
                  onChange={(event) => setPartySize(event.target.value)}
                  aria-invalid={errors.partySize ? "true" : undefined}
                >
                  {Array.from({ length: 10 }, (_, index) => index + 1).map(
                    (size) => (
                      <option key={size} value={size}>
                        {size}
                      </option>
                    ),
                  )}
                </select>
                {errors.partySize && (
                  <p className="field-err">{errors.partySize}</p>
                )}
              </div>
              <FormInput
                id="reservation-phone"
                name="phone"
                label="Phone"
                type="tel"
                inputMode="tel"
                autoComplete="tel"
                placeholder="01XXXXXXXXX"
                value={phone}
                onChange={(event) => setPhone(event.target.value)}
                error={errors.phone}
              />
              <div className="field">
                <label htmlFor="reservation-note">Note (optional)</label>
                <textarea
                  id="reservation-note"
                  className="form-control"
                  rows="4"
                  maxLength="500"
                  value={note}
                  onChange={(event) => setNote(event.target.value)}
                />
              </div>
              <button type="submit" className="btn-solid" disabled={saving}>
                {saving ? "Sending reservation..." : "Book a table"}
              </button>
            </form>
          )}
        </div>
      </section>
    </main>
  );
}
