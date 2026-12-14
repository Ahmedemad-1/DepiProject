# Data Flow Diagram

## Level 0 (Context Diagram)

```mermaid
flowchart LR
  Visitor((Visitor)) -->|Browse / Search / Contact| System[VELORA Restaurant Platform]
  System -->|Menu & Dish Details| Visitor
  Customer((Customer)) -->|Register / Login / Pickup Order / Reservation| System
  System -->|Order Tracking / Booking Status| Customer
  Admin((Admin)) -->|Menu CRUD / Status Updates| System
  System -->|Operations Dashboard & Queues| Admin
```

## Level 1 (Core Processes & Data Stores)

```mermaid
flowchart TD
  Customer((Customer)) --> P1[1.0 Browse & Filter Menu]
  P1 <--> D1[(Menu & Categories)]
  Customer --> P2[2.0 Manage Cart]
  P2 --> P3[3.0 Place Pickup Order]
  P3 <--> D2[(Users & Auth)]
  P3 <--> D1
  P3 --> D3[(Orders & Order Items)]
  Customer --> P4[4.0 Request Table Reservation]
  P4 <--> D4[(Reservations)]
  Admin((Admin)) --> P5[5.0 Manage Menu, Orders & Reservations]
  P5 <--> D1
  P5 <--> D3
  P5 <--> D4
```
