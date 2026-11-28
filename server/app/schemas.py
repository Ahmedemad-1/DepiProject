"""Pydantic request and response schemas for the camelCase API."""

import json
from datetime import date, datetime
from typing import Literal

from pydantic import AliasChoices, BaseModel, ConfigDict, EmailStr, Field, field_validator, model_validator


class ApiModel(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)


class UserPublic(ApiModel):
    id: int
    name: str
    email: EmailStr
    phone: str | None = None
    role: Literal["customer", "admin"]


class RegisterRequest(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    password: str = Field(min_length=6)
    phone: str | None = Field(default=None, pattern=r"^01[0-9]{9}$")

    @field_validator("password")
    @classmethod
    def validate_bcrypt_password_size(cls, value):
        if len(value.encode("utf-8")) > 72:
            raise ValueError("Password must be no more than 72 UTF-8 bytes")
        return value


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class AuthResponse(BaseModel):
    accessToken: str
    tokenType: str = "bearer"
    user: UserPublic


class ExtraInput(BaseModel):
    name: str = Field(min_length=1)
    nameAr: str | None = None
    price: float = Field(ge=0)


class ExtraOut(ApiModel):
    name: str
    nameAr: str | None = Field(default=None, validation_alias=AliasChoices("nameAr", "name_ar"))
    price: float


class CategoryOut(ApiModel):
    id: int
    name: str
    nameAr: str | None = Field(default=None, validation_alias=AliasChoices("nameAr", "name_ar"))
    description: str | None = None
    image: str | None = None


class MenuItemInput(BaseModel):
    name: str = Field(min_length=1)
    nameAr: str | None = None
    description: str | None = None
    descriptionAr: str | None = None
    basePrice: float = Field(ge=0)
    image: str | None = None
    imageSquare: str | None = None
    categoryId: int
    availableSizes: list[Literal["small", "medium", "large"]] = Field(
        default_factory=lambda: ["small", "medium", "large"], min_length=1
    )
    isVegetarian: bool = False
    isAvailable: bool = True
    extras: list[ExtraInput] = Field(default_factory=list)


class MenuItemPatch(BaseModel):
    name: str | None = Field(default=None, min_length=1)
    nameAr: str | None = None
    description: str | None = None
    descriptionAr: str | None = None
    basePrice: float | None = Field(default=None, ge=0)
    image: str | None = None
    imageSquare: str | None = None
    categoryId: int | None = None
    availableSizes: list[Literal["small", "medium", "large"]] | None = Field(
        default=None, min_length=1
    )
    isVegetarian: bool | None = None
    isAvailable: bool | None = None
    extras: list[ExtraInput] | None = None


class MenuItemOut(ApiModel):
    id: int
    name: str
    nameAr: str | None = Field(default=None, validation_alias=AliasChoices("nameAr", "name_ar"))
    description: str | None = None
    descriptionAr: str | None = Field(default=None, validation_alias=AliasChoices("descriptionAr", "description_ar"))
    basePrice: float = Field(validation_alias=AliasChoices("basePrice", "base_price"))
    image: str | None = None
    imageSquare: str | None = Field(default=None, validation_alias=AliasChoices("imageSquare", "image_square"))
    categoryId: int = Field(validation_alias=AliasChoices("categoryId", "category_id"))
    availableSizes: list[str] = Field(validation_alias=AliasChoices("availableSizes", "available_sizes"))
    isVegetarian: bool = Field(validation_alias=AliasChoices("isVegetarian", "is_vegetarian"))
    isAvailable: bool = Field(validation_alias=AliasChoices("isAvailable", "is_available"))
    extras: list[ExtraOut] = Field(default_factory=list)

    @field_validator("availableSizes", mode="before")
    @classmethod
    def parse_available_sizes(cls, value):
        if isinstance(value, str):
            return json.loads(value)
        return value


class OrderItemInput(BaseModel):
    menuItemId: int
    quantity: int = Field(gt=0)
    size: Literal["small", "medium", "large"] = "medium"
    extras: list[str] = Field(default_factory=list)


class OrderCreate(BaseModel):
    pickupTime: datetime
    paymentMethod: Literal["cash", "card_demo"]
    items: list[OrderItemInput] = Field(min_length=1)

    @model_validator(mode="before")
    @classmethod
    def reject_payment_card_data(cls, value):
        markers = ("cardnumber", "expiry", "expiration", "cvv", "cvc")

        def contains_card_field(data):
            if isinstance(data, dict):
                for key, nested in data.items():
                    normalized = str(key).replace("_", "").replace("-", "").lower()
                    if any(marker in normalized for marker in markers):
                        return True
                    if contains_card_field(nested):
                        return True
            elif isinstance(data, list):
                return any(contains_card_field(item) for item in data)
            return False

        if contains_card_field(value):
            raise ValueError("Card details are not accepted by this API")
        return value


class OrderItemOut(ApiModel):
    id: int
    orderId: int = Field(validation_alias=AliasChoices("orderId", "order_id"))
    menuItemId: int | None = Field(default=None, validation_alias=AliasChoices("menuItemId", "menu_item_id"))
    name: str
    quantity: int
    size: str
    extras: list[str] = Field(default_factory=list)
    price: float

    @field_validator("extras", mode="before")
    @classmethod
    def parse_extras(cls, value):
        if isinstance(value, str):
            return json.loads(value) if value else []
        return value


class OrderOut(ApiModel):
    id: int
    userId: int = Field(validation_alias=AliasChoices("userId", "user_id"))
    pickupTime: str = Field(validation_alias=AliasChoices("pickupTime", "pickup_time"))
    paymentMethod: Literal["cash", "card_demo"] = Field(validation_alias=AliasChoices("paymentMethod", "payment_method"))
    subtotal: float
    total: float
    status: str
    createdAt: str = Field(validation_alias=AliasChoices("createdAt", "created_at"))
    items: list[OrderItemOut] = Field(default_factory=list)


class OrderStatusUpdate(BaseModel):
    status: Literal["preparing", "ready", "picked_up", "cancelled"]


class ReservationCreate(BaseModel):
    date: date
    time: str
    partySize: int = Field(ge=1, le=10)
    phone: str | None = Field(default=None, pattern=r"^01[0-9]{9}$")
    note: str | None = None


class ReservationUpdate(BaseModel):
    status: Literal["confirmed", "cancelled"]


class ReservationOut(ApiModel):
    id: int
    userId: int = Field(validation_alias=AliasChoices("userId", "user_id"))
    date: str
    time: str
    partySize: int = Field(validation_alias=AliasChoices("partySize", "party_size"))
    phone: str | None = None
    note: str | None = None
    status: str


class SettingsOut(BaseModel):
    restaurantName: str
    currency: str
    openingHours: dict[str, str]
    sizeMultipliers: dict[str, float]
    reservation: dict[str, int]
    orderStatuses: list[str]
    reservationStatuses: list[str]
