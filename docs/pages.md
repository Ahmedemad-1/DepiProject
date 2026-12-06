# Pages, files, and owners

Every page and component below already exists. Some are implemented and some remain
placeholders; check the current file before editing. All routes are already registered in
`client/src/App.jsx`.

Owners are suggestions (see `CLAUDE.md` section 3). Change the `OWNER` line in a file if the team reassigns it.

All paths are inside `client/src/`.

## Public pages
| Route | File | Suggested owner |
|---|---|---|
| `/` | `pages/Home.jsx` (**built**: Velora hero, dish showcase, categories, about, booking band; data from the API) | Ahmed Taher |
| `/menu` | `pages/Menu.jsx` (**built**: tabs, search, price band in USD, vegetarian switch) | Ahmed Taher |
| `/menu/:id` | `pages/DishDetails.jsx` (**built**: size, extras, quantity, Add to Cart) | Ahmed Taher |
| `/cart` | `pages/Cart.jsx` (**built**: persisted cart lines, quantity controls, remove/clear, computed summary) | Shorouk |
| `/about` | `pages/About.jsx` (**built**, Velora page) | Ahmed Taher |
| `/contact` | `pages/Contact.jsx` (**built**, Velora page; EXTRA route that Nocturne did not have) | Ahmed Taher / Heba Talaat |
| `/login` | `pages/Login.jsx` (**built**: mock login or JWT login through the API service) | Heba Talaat |
| `/register` | `pages/Register.jsx` (**built**: mock registration or JWT registration through the API service) | Heba Talaat |
| `*` (404) | `pages/NotFound.jsx` (**built**) | Ahmed Taher |

## Customer pages (login required)
| Route | File | Suggested owner |
|---|---|---|
| `/reservation` | `pages/Reservation.jsx` (**built**: opening-hours, date, party-size, phone, duplicate-slot validation; needs browser verification) | Heba Talaat |
| `/checkout` | `pages/Checkout.jsx` (**implemented**: sends order items together; API service adapts to mock/real API; needs browser verification) | Shorouk |
| `/orders` | `pages/Orders.jsx` (**built**: customer-only order list with shared `OrderCard`; needs browser verification) | Shorouk |
| `/orders/:id` | `pages/OrderTracking.jsx` (**built**: status progress, refresh, owner check, cancellation; needs browser verification) | Shorouk |
| `/profile` | `pages/Profile.jsx` (**built**: customer details, reservations, pending cancellation, logout; needs browser verification) | Heba Talaat |

## Admin pages (role = admin)
| Route | File | Suggested owner |
|---|---|---|
| `/admin` | `pages/admin/Dashboard.jsx` (**implemented; needs browser verification**) | Heba Talaat |
| `/admin/menu` | `pages/admin/ManageMenu.jsx` (**implemented; needs browser verification**) | Heba Talaat |
| `/admin/orders` | `pages/admin/ManageOrders.jsx` (**implemented; needs browser verification**) | Heba Talaat |
| `/admin/reservations` | `pages/admin/ManageReservations.jsx` (**implemented; needs browser verification**) | Heba Talaat |

## Components (`components/`)
| File | Used by | Suggested owner |
|---|---|---|
| `Layout.jsx`, `Navbar.jsx`, `Footer.jsx`, `Logo.jsx`, `BrandLink.jsx`, `AddressLink.jsx`, `Email.jsx` | every page (**built**: Velora look, links by role, cart count, mobile menu) | Shared (Ahmed Taher) |
| `Img.jsx`, `Dropdown.jsx`, `HeroBackdrop.jsx`, `MenuShowcase.jsx`, `WaitingTable.jsx` | Velora building blocks (**built**) | Ahmed Taher |
| `ProtectedRoute.jsx` | route guard (checks login and admin role in development and production) | Heba Talaat |
| `DishCard.jsx` | Home, Menu (**built**) | Ahmed Taher |
| `CategoryTabs.jsx`, `SearchBar.jsx`, `FilterBar.jsx` | Menu (placeholders: Velora's Menu page already does this inline) | Ahmed Taher |
| `SizeSelector.jsx`, `ExtrasSelector.jsx` | DishDetails (placeholders: done inline in the Velora page) | Ahmed Taher |
| `QuantitySelector.jsx` | DishDetails, CartItem | Shared |
| `CartItem.jsx`, `OrderSummary.jsx` | Cart | Shorouk (**built**) |
| `OrderCard.jsx`, `StatusStepper.jsx` | Orders, OrderTracking | Shorouk (**built**) |
| `StatusBadge.jsx` | Orders, Profile, admin pages | Shared |
| `FormInput.jsx` | Login, Register, Reservation, Checkout | Heba Talaat |
| `DishForm.jsx`, `ConfirmModal.jsx` | ManageMenu, Profile | Heba Talaat |
| `Loader.jsx`, `ErrorMessage.jsx` | any page that loads data (**built**, Velora style) | Shared |
| `PagePlaceholder.jsx` | helper used by optional selector components that remain placeholders; required page flows are implemented inline | – |

## Context, services, utils
| File | What it is |
|---|---|
| `context/AuthContext.jsx` | `useAuth()` gives `{ user, login, logout }`; user state is saved in localStorage and the API service manages the JWT separately. Owner: Heba Talaat |
| `context/CartContext.jsx` | **Working**: `useCart()` gives `{ items, itemCount, total, addItem, updateQuantity, removeItem, clearCart }`, saved in localStorage. Cart and Orders pages use this context. |
| `hooks/useMenu.js` | loads dishes + categories once (Home, Menu, showcase, DishDetails) |
| `services/api.js` | All network calls; selects json-server or FastAPI with `VITE_API_MODE` and maps the API differences |
| `utils/formatPrice.js` | `formatPrice()`, `calcUnitPrice()`, `SIZE_MULTIPLIERS` |
| `utils/cart.js` | `makeLineId()` (same dish + size + extras = same cart line) |
| `utils/links.js`, `utils/splash.js` | `telHref()`; hides the loading splash (from Velora) |
| `utils/validators.js` | email / phone / password checks |
| `utils/constants.js` | order and reservation statuses, labels, `NEXT_ORDER_STATUS` |
| `utils/storage.js` | safe `loadJSON` / `saveJSON` / `removeKey` for localStorage |
| `utils/translations.js` | all UI text (English now, Arabic later) |
| `config/brand.js`, `config/photos.js` | restaurant name, tagline, address, phone, hours (one place); site photo paths. Owner: Ahmed Taher |
| `styles/theme.css`, `layout.css`, `home.css`, `components.css`, `menu.css`, `dish-details.css`, `pages.css`, `fonts.css`, `loader.css` | the Velora design system (rules: `docs/design/ui-guidelines.md`). Do not edit. Owner: Ahmed Taher |
| `styles/app.css` | the only place for NEW css (new class names). |
| `../public/images/*`, `../public/fonts/*`, `../public/logo.svg` | Velora site photos, fonts and logo. Dish photos are missing: add them using the names in `db.json` |

Every document the project needs is listed in `docs/DELIVERABLES.md`.
