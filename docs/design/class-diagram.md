# Class Diagram

```mermaid
classDiagram
  class User {
    +int id
    +str name
    +str email
    +str phone
    +str role
    +verifyPassword()
  }
  class Category {
    +int id
    +str name
    +str nameAr
    +str description
    +str image
  }
  class MenuItem {
    +int id
    +int categoryId
    +str name
    +float basePrice
    +list availableSizes
    +bool isVegetarian
    +bool isAvailable
    +calcUnitPrice(size, extras)
  }
  class MenuItemExtra {
    +int id
    +int menuItemId
    +str name
    +float price
  }
  class Order {
    +int id
    +int userId
    +datetime pickupTime
    +str paymentMethod
    +str status
    +float total
    +advanceStatus()
    +cancel()
  }
  class OrderItem {
    +int id
    +int orderId
    +int menuItemId
    +str nameSnapshot
    +str size
    +int quantity
    +float unitPrice
  }
  class Reservation {
    +int id
    +int userId
    +date date
    +str time
    +int partySize
    +str status
    +confirm()
    +cancel()
  }

  Category "1" --> "*" MenuItem
  MenuItem "1" --> "*" MenuItemExtra
  User "1" --> "*" Order
  User "1" --> "*" Reservation
  Order "1" --> "*" OrderItem
  OrderItem "*" --> "1" MenuItem
```
