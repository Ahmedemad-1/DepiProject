"""Pydantic request and response schemas for the camelCase API."""

import json
from datetime import date, datetime
from typing import Annotated, Literal

from email_validator import EmailNotValidError, validate_email
from pydantic import AfterValidator, AliasChoices, BaseModel, ConfigDict, Field, field_validator, model_validator


def _validate_app_email(value: str) -> str:
    try:
        # Allow reserved .test domains used by seeded demo accounts.
        return validate_email(
            value, check_deliverability=False, test_environment=True
        ).normalized
    except EmailNotValidError as exc:
        raise ValueError(str(exc)) from exc


AppEmail = Annotated[str, AfterValidator(_validate_app_email)]


def _trim_name(value: str | None) -> str | None:
    if value is None:
        return None
    value = value.strip()
    if not value:
        raise ValueError("Name cannot be empty")
    return value


def _validate_unique_extra_names(extras):
    if extras is None:
        return None
    names = [extra.name.casefold() for extra in extras]
    if len(names) != len(set(names)):
        raise ValueError("Extra names must be unique")
    return extras


class ApiModel(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)


class UserPublic(ApiModel):
    id: int
    name: str
    email: AppEmail
    phone: str | None = None
    role: Literal["customer", "admin"]


class RegisterRequest(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: AppEmail
    password: str = Field(min_length=6)
    phone: str | None = Field(default=None, pattern=r"^01[0-9]{9}$")

    @field_validator("name", mode="before")
    @classmethod
    def trim_name(cls, value):
        return _trim_name(value)

    @field_validator("password")
    @classmethod
    def validate_bcrypt_password_size(cls, value):
        if len(value.encode("utf-8")) > 72:
            raise ValueError("Password must be no more than 72 UTF-8 bytes")
        return value


class LoginRequest(BaseModel):
    email: AppEmail
    password: str


class AuthResponse(BaseModel):
    accessToken: str
    tokenType: str = "bearer"
    user: UserPublic


class ExtraInput(BaseModel):
    name: str = Field(min_length=1)
    nameAr: str | None = None
    price: float = Field(ge=0)

    @field_validator("name", mode="before")
    @classmethod
    def trim_name(cls, value):
        return _trim_name(value)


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

    @field_validator("name", mode="before")
    @classmethod
    def trim_name(cls, value):
        return _trim_name(value)

    @field_validator("extras")
    @classmethod
    def validate_unique_extras(cls, value):
        return _validate_unique_extra_names(value)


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

    @field_validator("name", mode="before")
    @classmethod
    def trim_name(cls, value):
        return _trim_name(value)

    @field_validator("extras")
    @classmethod
    def validate_unique_extras(cls, value):
        return _validate_unique_extra_names(value)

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
        markers = ("card", "expiry", "expiration", "cvv", "cvc", "securitycode")

        def contains_card_field(data):
            if isinstance(data, dict):
                for key, nested in data.items():
                    normalized = str(key).replace("_", "").replace("-", "").lower()
                    if normalized == "number" or any(
                        marker in normalized for marker in markers
                    ):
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
    time: str = Field(pattern=r"^(?:[01]\d|2[0-3]):[0-5]\d$")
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
