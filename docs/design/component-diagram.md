# Component Diagram

```mermaid
flowchart TD
  App[App.jsx / React Router] --> Layout[Layout + Navbar + Footer]
  App --> Public[Public Pages: Home, Menu, DishDetails, About, Contact, Login, Register]
  App --> Protected[ProtectedRoute]
  Protected --> Customer[Customer Pages: Cart, Checkout, Orders, OrderTracking, Reservation, Profile]
  Protected --> Admin[Admin Pages: Dashboard, ManageMenu, ManageOrders, ManageReservations]

  Public --> Shared[Shared UI: DishCard, Img, Dropdown, FormInput, Loader, ErrorMessage]
  Customer --> Shared
  Admin --> Shared

  Public --> Contexts[AuthContext & CartContext]
  Customer --> Contexts
  Admin --> Contexts

  Public --> API[client/src/services/api.js]
  Customer --> API
  Admin --> API
  API -->|VITE_API_MODE=mock| Mock[(json-server :3001)]
  API -->|VITE_API_MODE=real| Real[(FastAPI + SQLite :8000)]
```
