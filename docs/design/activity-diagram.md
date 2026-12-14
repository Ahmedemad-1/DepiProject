# Activity Diagram (Order & Pickup Flow)

```mermaid
flowchart TD
  A([Start]) --> B[Browse menu and filter dishes]
  B --> C[Open dish details]
  C --> D{Dish available?}
  D -- No --> B
  D -- Yes --> E[Select size and extras, add to cart]
  E --> F{Logged in?}
  F -- No --> G[Login or register account]
  G --> H[Open Checkout]
  F -- Yes --> H
  H --> I[Select pickup time and payment method]
  I --> J{Demo card ends in 0000?}
  J -- Yes --> K[Show card declined error]
  K --> I
  J -- No --> L[POST /orders: server validates time and computes total]
  L --> M([Track live order status])
```
