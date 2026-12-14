# API contract

The frontend can use either the **json-server** mock from `server/mock/db.json` or the
FastAPI backend. Both use the project's camelCase data fields.

Mock base URL: `http://localhost:3001` (json-server)

Real backend base URL: `http://localhost:8000` (FastAPI). Set `VITE_API_MODE=real` and
`VITE_API_URL` in `client/.env` to use it.

## Mock API (json-server) – what exists today
| Method | Path | Purpose |
|---|---|---|
| GET | `/settings` | Opening hours, size multipliers, statuses |
| GET | `/categories` | All categories |
| GET | `/menuItems` | All dishes. Filters: `?categoryId=4`, `?isVegetarian=true`, `?q=pizza` |
| GET | `/menuItems/:id` | One dish |
| POST / PATCH / DELETE | `/menuItems`, `/menuItems/:id` | Admin: add / edit / delete a dish |
| GET | `/users?email=...` | Used for the demo login |
| POST | `/users` | Register |
| POST | `/orders` + `/orderItems` | Create an order and its items |
| GET | `/orders?userId=2` | My orders |
| GET | `/orderItems?orderId=1` | Items of an order |
| PATCH | `/orders/:id` | Admin: change `status` |
| POST | `/reservations` | Create a reservation |
| GET | `/reservations?userId=2` | My reservations |
| PATCH | `/reservations/:id` | Admin: confirm / cancel (`status`) |

## Real backend
| Method | Path | Notes |
|---|---|---|
| GET | `/health` | Public; `{"status":"ok"}` |
| POST | `/auth/register` | Public; creates a customer and returns a token + safe user; 201, 409 duplicate email |
| POST | `/auth/login` | Public; returns a token + safe user; 401 for invalid credentials |
| GET | `/categories` | Public; includes optional `description` and `image` |
| GET | `/settings` | Public; returns settings stored in SQLite |
| PUT | `/settings` | Admin; replaces settings stored in SQLite |
| GET | `/menu` | Public; filters: `categoryId`, `isVegetarian`, `q` |
| GET | `/menu/{id}` | Public; 404 when missing |
| POST | `/menu` | Admin; creates a dish; 201 |
| PUT / PATCH | `/menu/{id}` | Admin; replace or partially update a dish |
| DELETE | `/menu/{id}` | Admin; 204; old order lines keep their copied name and price |
| POST | `/orders` | Customer; nested items; server checks pickup time against opening hours and computes every price and total; 201 |
| GET | `/orders` | Customer: own orders. Admin: all orders |
| GET | `/orders/{id}` | Owner or admin; includes nested `items`; 403 for another customer |
| PATCH | `/orders/{id}/status` | Admin advances status or cancels while `received`; owner may cancel their own order while `received` |
| POST | `/reservations` | Customer; `time` must be local `HH:MM`; starts as `pending`; rejects past dates, past times today, and times outside opening hours; 201 |
| GET | `/reservations` | Customer: own. Admin: all |
| PATCH | `/reservations/{id}` | Admin confirms/cancels; owner may cancel their own pending reservation |

Menu create/update trims required dish and extra names and rejects names that become blank. Extra names must be unique within one dish, ignoring letter case, so the order API can resolve each selected extra to exactly one price.

All protected routes require `Authorization: Bearer <token>`. Missing or invalid tokens return 401; customer access to admin-only actions returns 403. The real API nests `items` in an order and uses JWT authentication; the mock keeps order items in a separate `orderItems` collection. The frontend adapter handles these differences.

Registration and login return `{ "accessToken": "...", "tokenType": "bearer", "user": { "id", "name", "email", "phone", "role" } }`. Passwords and password hashes are never included in responses.

### Real order request
```json
{
  "pickupTime": "2030-01-01T18:30:00",
  "paymentMethod": "cash",
  "items": [
    { "menuItemId": 117, "quantity": 2, "size": "medium", "extras": [] }
  ]
}
```

The API ignores client-supplied user IDs, prices, and totals. It rejects pickup times in the past or outside `settings.openingHours`, checks availability, supported sizes and extras, then returns the computed order with nested `items`. Naive `pickupTime` values and reservation date checks use the restaurant timezone `Africa/Cairo`, regardless of the backend host timezone. Card numbers, expiry dates, and CVVs are not accepted by this API. `card_demo` is only a payment-method label.

Validation errors use FastAPI's JSON `detail`; business-rule errors use a clear string detail. Common statuses are 400 (invalid business input), 401 (not signed in), 403 (not allowed), 404 (missing record), 409 (conflict or invalid state transition), and 422 (request validation).

## Additions made by the Velora merge (backward compatible)
- `categories[].description` (string, optional, may be empty): short line shown on category cards and the Menu page.
- `categories[].image` (string, optional): photo for a category card (a URL or `/images/...` path).
- `menuItems[].imageSquare` (string, optional): a second, square photo; when missing the website uses `image`.
- `menuItems[].descriptionAr` (string, optional) and `menuItems[].availableSizes` (array of supported size names): these fields are present in the mock data and are retained by the real API.
- Each `availableSizes` array lists the sizes that dish actually offers; it can contain one or more of `small`, `medium`, and `large`.
- SQL stores these JSON field names in snake_case columns: `categories.description`, `categories.image`, `menu_items.description_ar`, `menu_items.image_square`, and `menu_items.available_sizes`. `available_sizes` stores a JSON array of size names.
- **Velora's 13 original dishes were added to `menuItems`** (ids 117-129, in Velora's order) with their original names, descriptions, vegetarian flags and local photo files in `client/public/images/`, plus 7 categories (ids 13-19: Starters, Salads, Pizza, Pasta, Burgers, Main Courses, Drinks). All 82 menu dishes now resolve to local image files under `client/public/images/` (`npm run check:images`). `nameAr` and `descriptionAr` are stored for future Arabic localization.
- **Currency is now US dollars.** `settings.currency` = "USD". Velora's 13 dishes keep their original dollar prices. The original dishes, their extras and the 4 sample orders were converted from EGP at a flat **50 EGP = $1** (`price / 50`, 2 decimals), so most Egyptian dishes cost under $5 (range $0.20 to $19). Edit prices in the database or with the menu editor. Prices may have cents; unit price is rounded to cents.
- `settings.restaurantName` defaults to `"VELORA"` in the database.
- No field was renamed or removed. The website uses `categoryId`, `basePrice`, `availableSizes`, `extras`, `isVegetarian`, `isAvailable`, `image` of each menu item.
- The contact form does not use this API: it posts to Web3forms (`sendContactMessage` in `services/api.js`, key from `VITE_WEB3FORMS_KEY`).

- **Menu trimmed:** 47 duplicate or minor Egyptian dishes were removed (116 -> 69; with Velora's 13 the menu has 82). Ids are NOT renumbered, so `menuItems` ids have gaps (never assume ids are 1..N). Dishes used by the sample orders were kept. The list of removed dishes is in `docs/MERGE_REPORT.md` section 10.

## Data rules
- Size multipliers: small = 0.7, medium = 1, large = 1.2 (`settings.sizeMultipliers`)
- Unit price = `basePrice × size multiplier + selected extras`
- Order statuses: `received → preparing → ready → picked_up` (cancel only before `preparing`)
- Reservation: party size 1–10, no past dates or same-day past times, within opening hours
- Order JSON example:
```json
{ "userId": 2, "pickupTime": "2030-01-01T20:15", "paymentMethod": "cash",
  "subtotal": 207, "total": 207, "status": "received", "createdAt": "2030-01-01T19:40:00" }
```
