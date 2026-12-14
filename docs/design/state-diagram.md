# State Diagrams

## Order Lifecycle

```mermaid
stateDiagram-v2
  [*] --> received: Order placed
  received --> preparing: Admin advances
  received --> cancelled: Customer or Admin cancels
  preparing --> ready: Admin advances
  ready --> picked_up: Admin completes pickup
  picked_up --> [*]
  cancelled --> [*]
```

## Reservation Lifecycle

```mermaid
stateDiagram-v2
  [*] --> pending: Customer submits request
  pending --> confirmed: Admin confirms
  pending --> cancelled: Customer or Admin cancels
  confirmed --> cancelled: Admin cancels
  confirmed --> [*]
  cancelled --> [*]
```
