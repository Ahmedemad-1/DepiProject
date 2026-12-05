/**
 * PAGE    : About
 * ROUTE   : /about
 * OWNER   : Ahmed Taher (suggested - change if the team reassigns)
 * PURPOSE : The restaurant story and values (static content, no API calls).
 * ORIGIN  : Velora page by [FRIEND'S NAME], text unchanged except that the name comes from BRAND.
 */
import { Link } from "react-router-dom";
import { ArrowRight } from "lucide-react";
import Img from "../components/Img.jsx";
import { sitePhoto } from "../config/photos.js";
import { BRAND } from "../config/brand.js";

const values = [
  [
    "A varied menu",
    "Browse Egyptian favorites, grilled dishes, pizza, pasta, burgers, desserts, and drinks.",
  ],
  [
    "Choose your options",
    "Available sizes differ by dish, and some dishes offer optional extras.",
  ],
  [
    "Order for pickup",
    "Place an order online and pick it up at the restaurant.",
  ],
  [
    "Reserve a table",
    "Use the reservation form to request a date, time, and party size.",
  ],
];

export default function About() {
  return (
    <main id="main">
      <section
        className="page-head"
        style={{ "--photo": `url(${sitePhoto.aboutHead})` }}
      >
        <div className="container">
          <p className="tag">About {BRAND.name}</p>
          <h1>About the Restaurant</h1>
          <p className="lead">
            Explore the menu, order for pickup, or request a table for your
            visit.
          </p>
        </div>
      </section>

      <section className="sec" aria-labelledby="story-h">
        <div className="container">
          <div className="row align-items-center gx-4 gy-5 gx-lg-5">
            <div className="col-md-5">
              <div className="about-frame">
                <div className="about-clip">
                  <Img
                    src={sitePhoto.about}
                    alt={`A warm lamp glowing over a set table in the ${BRAND.name} dining room`}
                    className="about-img"
                  />
                </div>
              </div>
            </div>
            <div className="col-md-7 col-lg-6 about-offset">
              <h2 id="story-h">What you will find on the menu</h2>
              <p>
                The {BRAND.name} menu brings together Egyptian favorites,
                grilled dishes, pizza, pasta, burgers, desserts, and drinks.
              </p>
              <p className="muted">
                Order dishes for pickup or use the reservation form to request
                a table. Each menu item lists its available sizes and extras.
              </p>
              <Link to="/menu" className="btn-ghost mt-3">
                View the menu{" "}
                <ArrowRight className="arrow" size={16} aria-hidden="true" />
              </Link>
            </div>
          </div>
        </div>
      </section>

      <section className="sec light" aria-labelledby="values-h">
        <div className="container">
          <div className="head">
            <h2 id="values-h">What we care about</h2>
            <p className="muted">
              Four ideas shape every plate and every evening.
            </p>
          </div>
          <div className="values">
            {values.map(([title, text], i) => (
              <article key={title} className="value">
                <span className="num" aria-hidden="true">
                  {String(i + 1).padStart(2, "0")}
                </span>
                <h3>{title}</h3>
                <p>{text}</p>
              </article>
            ))}
          </div>
        </div>
      </section>

      <section className="sec promo text-center" aria-labelledby="visit-h">
        <Img src={sitePhoto.bookTable} alt="" className="promo-img" />
        <div className="container">
          <h2 id="visit-h">Plan your visit</h2>
          <p className="mx-auto mb-4" style={{ maxWidth: 520 }}>
            Request a table for your visit, or browse the menu to choose a
            pickup order.
          </p>
          <div className="d-flex flex-wrap justify-content-center gap-3">
            <Link to="/reservation" className="btn-solid">
              Book a Table
            </Link>
            <Link to="/contact" className="btn-ghost">
              Contact Us
            </Link>
          </div>
        </div>
      </section>
    </main>
  );
}
