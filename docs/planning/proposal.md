# Project Proposal

## Overview
**VELORA** is a responsive restaurant web application built with React 19 and FastAPI for browsing a curated 82-dish menu across 19 categories, customizing dishes with sizes and extras, placing pickup orders with live status tracking, requesting table reservations, and managing operations through an integrated Admin dashboard. It serves three user roles: **Visitor**, **Customer**, and **Admin**.

## Problem and Objectives
Customers often need to call or visit a restaurant just to check available dishes and prices, have no visibility into pickup preparation progress, and rely on manual phone reservations. Restaurant staff also lack a single unified console to update dish availability, advance order queues, and confirm table requests.

**Project objectives:**
1. Enable visitors to browse, search, and filter 82 dishes by category, price band, and vegetarian flag, and save customized items to a persistent browser cart.
2. Allow authenticated customers to place pickup orders (with cash or demo-card validation) and track progress (`received -> preparing -> ready -> picked_up`).
3. Allow authenticated customers to submit and review table reservations within restaurant opening hours (`08:00–23:59`, party size `1–10`).
4. Provide an Admin dashboard to manage menu items, update pickup order statuses, and confirm or cancel reservations.
5. Enforce all pricing, timezone (`Africa/Cairo`), and role-based access rules consistently on both the React client and FastAPI backend.

## Scope
- **In scope:** 18-route React SPA (`Home`, `Menu`, `DishDetails`, `Cart`, `About`, `Contact`, `Login`, `Register`, `Checkout`, `Orders`, `OrderTracking`, `Reservation`, `Profile`, and 4 Admin pages), `json-server` mock mode, `FastAPI + SQLAlchemy + SQLite` real backend, automated tests, and documentation.
- **Out of scope:** Third-party courier delivery tracking, live payment gateway processing (`card_demo` is a safe demonstration flow only), and real-time chat.

## Expected Outcomes
- Complete, runnable React + FastAPI source code with verified `82/82` local dish assets.
- `46/46` passing backend tests and `13/13` passing E2E browser acceptance tests.
- Complete documentation package (`README.md`, `docs/api.md`, `docs/project-documentation.pdf`, `docs/design/wireframes/`, `docs/presentation/presentation.pptx`).
