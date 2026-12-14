# Key Performance Indicators

| KPI | Target | Verified Result (14 Dec 2026) |
|---|---|---|
| Full end-to-end flow (`menu -> cart -> order -> admin -> tracking`) | Zero errors | **Pass:** Verified live in Chrome against FastAPI `:8000` (Order `#7`, 0 console errors) |
| Core features implemented (`18` routes, auth, cart, checkout, tracking, reservations, admin) | Complete | **Pass:** All 18 React routes and FastAPI routers implemented |
| Automated backend API & schema tests | Pass all cases | **46 / 46 passed** (`pytest` in `server/.venv`) |
| Manual E2E acceptance test cases (`T1–T13`) | At least 90% | **13 / 13 passed (100%)** |
| Responsive layout on mobile and desktop | No horizontal overflow | **Pass:** Verified at `1440×900` desktop and `470 CSS px` mobile width |
| Dual-mode API switching (`VITE_API_MODE` + `VITE_API_URL`) | Works across `mock` and `real` | **Pass:** Verified with both `json-server :3001` and `FastAPI :8000` |
| Dish photo coverage (`npm run check:images`) | All menu dishes have photos | **82 / 82 local dish photos found** (`0` broken images in `/menu`) |
