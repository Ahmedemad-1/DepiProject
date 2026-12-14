# Sequence Diagram: Place a Pickup Order

```mermaid
sequenceDiagram
  actor Customer
  participant UI as React Client (Checkout)
  participant Adapter as services/api.js
  participant API as FastAPI Backend
  participant DB as SQLite Database

  Customer->>UI: Choose pickup time & payment method
  Customer->>UI: Click Place Order
  alt Demo card ending in 0000
    UI-->>Customer: Show declined-card error (no API call)
  else Valid Cash or Demo Card
    UI->>Adapter: createOrder(payload)
    Adapter->>API: POST /orders (Bearer JWT)
    API->>DB: Load dishes & extras, check availability
    alt Unavailable dish or invalid pickup time
      API-->>Adapter: 400 / 409 error
      Adapter-->>UI: Show error message
    else Valid order
      API->>API: Compute unit prices & total server-side
      API->>DB: Insert orders + order_items snapshot
      API-->>Adapter: 201 Created (order + nested items)
      Adapter-->>UI: Clear cart & redirect to /orders/:id
      UI-->>Customer: Show live StatusStepper (Received)
    end
  end
```
