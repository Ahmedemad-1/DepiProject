# Use Case Diagram

```mermaid
flowchart LR
  V([Visitor])
  C([Customer])
  A([Admin])
  V --> UC1(Browse menu)
  V --> UC2(Add to cart)
  C --> UC3(Place pickup order)
  C --> UC4(Track order)
  C --> UC5(Reserve table)
  C --> UC6(Register / Login)
  A --> UC7(Manage menu)
  A --> UC8(Manage orders)
  A --> UC9(Manage reservations)
```

## Use case descriptions

### UC1: Browse menu

| Field | Description |
|---|---|
| Actor | Visitor or customer |
| Preconditions | The website is available. |
| Main steps | Open the menu; browse categories; search by dish name; filter by category, price, or vegetarian status; open a dish to see its details. |
| Alternatives | If a request fails, show an error and retry option. If no dishes match, show an empty result. |
| Result | The user sees the matching dishes and may continue to dish details. |

### UC2: Add a dish to the cart

| Field | Description |
|---|---|
| Actor | Visitor or customer |
| Preconditions | A dish is available and has at least one supported size. |
| Main steps | Open dish details; choose an offered size and any supported extras; set the quantity; add the selection to the cart. |
| Alternatives | An unavailable dish cannot be added. A different size or extras selection creates a separate cart line. |
| Result | The cart shows the selected dish, options, quantity, and computed price. The cart persists after a page refresh. |

### UC3: Place a pickup order

| Field | Description |
|---|---|
| Actor | Signed-in customer |
| Preconditions | The customer is signed in and the cart contains at least one available dish. |
| Main steps | Review the cart; choose a pickup time; select cash or the demo card method; submit the order. The server checks dish availability and options, and calculates prices and totals. |
| Alternatives | A past or out-of-hours pickup time, unavailable dish, unsupported size/extra, or invalid payment details prevents order creation. A demo card ending in 0000 is declined; card details are not sent to or stored by the API. |
| Result | A valid order is created with status received and the customer can view its confirmation and tracking page. |

### UC4: Track an order

| Field | Description |
|---|---|
| Actor | Customer who owns the order; an admin may view any order |
| Preconditions | An order exists. A customer is signed in and owns it. |
| Main steps | Open order history or an order link; view order items and status; the tracking page refreshes its data when opened and every 30 seconds. |
| Alternatives | A customer who requests another customer's order is denied access. An order that cannot be found shows an error state. |
| Result | The authorized user sees the order and its current status. Admin status changes appear on the next refresh. |

### UC5: Reserve a table

| Field | Description |
|---|---|
| Actor | Signed-in customer |
| Preconditions | The customer is signed in. |
| Main steps | Choose a date, local time, party size, and contact details; submit the reservation. The API validates the date, HH:MM time, opening hours, party size, phone, and pending duplicate rule. |
| Alternatives | A past date or time, a time outside opening hours, party size outside 1 to 10, invalid phone, or duplicate pending booking is rejected with an error. |
| Result | A valid reservation is created as pending and appears in the customer's profile. The customer may cancel it while it remains pending. |

### UC6: Register or log in

| Field | Description |
|---|---|
| Actor | Visitor |
| Preconditions | The visitor can open the account page. |
| Main steps | For registration, enter a name, email, password, and optional phone; submit to create a customer account. For login, enter the account email and password; submit to authenticate. |
| Alternatives | Required fields, email, password length, and phone format are validated. Duplicate registration and incorrect login show clear errors. |
| Result | The user is signed in as a customer or admin according to the account role; protected pages enforce sign-in and role checks. |

### UC7: Manage the menu

| Field | Description |
|---|---|
| Actor | Admin |
| Preconditions | The admin is signed in with an admin role. |
| Main steps | View menu items; add or edit a dish, its category, price, sizes, extras, and vegetarian status; change availability; or remove an item. |
| Alternatives | Non-admin requests are denied. Invalid names, prices, categories, sizes, or duplicate extra names are rejected. |
| Result | Public menu reads return the updated menu. Existing order lines retain their copied dish name and price if a dish is removed. |

### UC8: Manage orders

| Field | Description |
|---|---|
| Actor | Admin |
| Preconditions | The admin is signed in with an admin role and an order exists. |
| Main steps | Open the order list; move an order through received, preparing, ready, and picked_up; or cancel it while it is received. |
| Alternatives | A customer cannot advance an order status. Invalid transitions and cancellation after preparing are rejected. |
| Result | The stored order status changes, and the owning customer sees it on the next tracking refresh. |

### UC9: Manage reservations

| Field | Description |
|---|---|
| Actor | Admin |
| Preconditions | The admin is signed in with an admin role and a reservation is pending. |
| Main steps | Open the reservation list; confirm or cancel a pending reservation. |
| Alternatives | Non-admin users cannot confirm a reservation. A customer may cancel only their own pending reservation. A completed reservation cannot be changed through this flow. |
| Result | The reservation status changes and is visible to the customer in the profile. |