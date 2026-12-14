"""Initial restaurant settings for a new database."""

DEFAULT_SETTINGS = {
    "restaurantName": "VELORA",
    "currency": "USD",
    "openingHours": {"open": "08:00", "close": "23:59"},
    "sizeMultipliers": {"small": 0.7, "medium": 1, "large": 1.2},
    "reservation": {"minPartySize": 1, "maxPartySize": 10},
    "orderStatuses": ["received", "preparing", "ready", "picked_up", "cancelled"],
    "reservationStatuses": ["pending", "confirmed", "cancelled"],
}
