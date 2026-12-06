<!--
FILE      : docs/user-manual.md
DEPI ITEM : Final Presentation & Reports - User Manual
OWNER     : Shorouk (suggested - change if the team reassigns)
DUE       : 4 Dec 2026
WHAT TO DO:
  1. Write simple instructions with screenshots for end users.
  2. Cover: browse the menu, order, track an order, reserve a table, and the admin guide.
  3. Take the screenshots from the deployed site.
Delete this comment block when the file is done.
-->

# VELORA Restaurant User Manual

This guide describes the customer and admin flows in the current application. Customer
accounts are required to place orders, make reservations, and open order history. The
admin area is limited to accounts with the admin role. Ask the project team for the demo
account details; do not use a real payment card because payment is only a demonstration.

## For customers

### Browse the menu and choose a dish

1. Open **Menu** from the navigation bar.
2. Search by dish name or use the category, price, and vegetarian filters.
3. Open a dish to see its description, available sizes, extras, and price.
4. Choose a size and any extras, set the quantity, then select **Add to Cart**.
5. Open the cart icon to review the selected items. Use the plus/minus controls to change
   quantity, **Remove** to delete a line, or **Clear Cart** to empty the cart. Different
   sizes or extra combinations appear as separate lines.

### Place a pickup order

1. Open the cart and select **Proceed to Checkout**.
2. Sign in or create a customer account if prompted. The cart is saved in this browser.
3. Choose an available pickup time and a payment option shown on the checkout form.
4. Review the order summary and submit the order.
5. After the confirmation, open the order to see its status. The restaurant updates the
   order through **received**, **preparing**, **ready**, and **picked up**.

Use only the demo payment inputs supplied by the application. Never enter real card
details. A customer can cancel an order while its status is **received**.

### Track an order

1. Select **My Orders** in the navigation bar.
2. Open an order to see its items, pickup details, and status progress.
3. The tracking page refreshes the order status periodically while open.
4. If the order is still **received**, use the cancellation action if you no longer need it.

Only the order owner and an admin can view that order.

### Reserve a table

1. Select **Book a Table**.
2. Sign in or create a customer account if prompted.
3. Choose a date and time within the displayed opening hours, enter the party size, and
   provide a valid Egyptian mobile number. Add a note if needed.
4. Submit the request. A new reservation starts as **pending**; the restaurant may confirm
   or cancel it.
5. Open **My Profile** to view your reservations. You can cancel a reservation while it is
   pending.

## For the admin

1. Sign in using an account with the admin role. Ask the project team for the demo account
   details; customer accounts cannot open the admin pages.
2. Open **Admin** to view the dashboard.
3. Open **Manage Menu** to add or edit dishes, change availability, or remove a dish.
4. Open **Manage Orders** to review orders and advance each order by one status step. An
   order can be cancelled while it is still **received**.
5. Open **Manage Reservations** to review requests and confirm or cancel pending
   reservations.

## Screenshots and verification

This manual's instructions are based on the current source and the local browser checks
recorded in [`docs/testing/test-plan.md`](testing/test-plan.md). Capture and add screenshots
of these flows from the deployed site after deployment. The live-site screenshots and
real-backend behavior have not been verified yet.
