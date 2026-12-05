/**
 * PAGE   : Login
 * ROUTE  : /login
 * PURPOSE: Sign in with the demo API and return the user to a protected page.
 */
import { useState } from "react";
import { Link, useLocation, useNavigate } from "react-router-dom";
import { ArrowRight } from "lucide-react";
import FormInput from "../components/FormInput.jsx";
import { useAuth } from "../context/AuthContext.jsx";
import { login as loginRequest } from "../services/api.js";
import { isValidEmail, isValidPassword } from "../utils/validators.js";
import { sitePhoto } from "../config/photos.js";

export default function Login() {
  const [values, setValues] = useState({ email: "", password: "" });
  const [errors, setErrors] = useState({});
  const [formError, setFormError] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const { login } = useAuth();
  const location = useLocation();
  const navigate = useNavigate();

  function validate() {
    const nextErrors = {};
    const email = values.email.trim();

    if (!email) nextErrors.email = "Enter your email address.";
    else if (!isValidEmail(email))
      nextErrors.email = "Enter a valid email address.";

    if (!values.password) nextErrors.password = "Enter your password.";
    else if (!isValidPassword(values.password))
      nextErrors.password = "Your password must be at least 6 characters.";

    return nextErrors;
  }

  function changeValue(event) {
    const { name, value } = event.target;
    setValues((current) => ({ ...current, [name]: value }));
    setErrors((current) => ({ ...current, [name]: undefined }));
    setFormError("");
  }

  async function submit(event) {
    event.preventDefault();
    if (submitting) return;

    const nextErrors = validate();
    setErrors(nextErrors);
    setFormError("");
    const firstInvalid = Object.keys(nextErrors)[0];
    if (firstInvalid) {
      document.getElementById(`login-${firstInvalid}`)?.focus();
      return;
    }

    setSubmitting(true);
    try {
      const user = await loginRequest(
        values.email.trim().toLowerCase(),
        values.password,
      );
      login(user);

      const from = location.state?.from;
      if (from?.pathname) {
        navigate(
          { pathname: from.pathname, search: from.search, hash: from.hash },
          { replace: true },
        );
      } else {
        navigate(user.role === "admin" ? "/admin" : "/", { replace: true });
      }
    } catch (error) {
      setFormError(
        error.message === "Invalid email or password"
          ? "Invalid email or password. Check both fields and try again."
          : "We couldn’t sign you in. Check your connection and try again.",
      );
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <main id="main">
      <section
        className="page-head auth-page-head"
        style={{ "--photo": `url(${sitePhoto.authHead})` }}
        aria-labelledby="login-title"
      >
        <div className="container">
          <p className="tag">Your place at the table</p>
          <h1 id="login-title">Welcome back</h1>
          <p className="lead">Sign in and pick up right where you left off.</p>
        </div>
      </section>
      <section className="sec auth-section" aria-labelledby="login-form-title">
        <div className="container">
          <div className="form-card auth-card" id="auth-form">
            <p className="auth-card-kicker">Sign in to your account</p>
            <h2 className="auth-card-title" id="login-form-title">
              Let’s get you seated.
            </h2>
            <p className="auth-card-copy">
              Use the email and password connected to your account.
            </p>
            <form onSubmit={submit} noValidate>
              <div className="d-grid gap-3">
                <FormInput
                  id="login-email"
                  label="Email address"
                  name="email"
                  type="email"
                  value={values.email}
                  onChange={changeValue}
                  error={errors.email}
                  autoComplete="email"
                  inputMode="email"
                />
                <FormInput
                  id="login-password"
                  label="Password"
                  name="password"
                  type="password"
                  value={values.password}
                  onChange={changeValue}
                  error={errors.password}
                  autoComplete="current-password"
                  minLength={6}
                />
              </div>
              {formError && (
                <p className="form-error" role="alert">
                  {formError}
                </p>
              )}
              <div className="auth-form-foot">
                <button
                  type="submit"
                  className="btn-solid auth-submit"
                  disabled={submitting}
                >
                  {submitting ? "Signing in…" : "Sign in"}
                  {!submitting && <ArrowRight size={16} aria-hidden="true" />}
                </button>
                <p className="auth-switch">
                  New to the table?{" "}
                  <Link to="/register#auth-form">Create an account</Link>
                </p>
              </div>
            </form>
          </div>
        </div>
      </section>
    </main>
  );
}
