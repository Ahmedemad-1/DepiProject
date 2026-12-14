"""API tests for authentication and role-based access control."""

import json
import os
import re
import sqlite3
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError
from sqlalchemy import CheckConstraint, create_engine, func, inspect, select
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

os.environ["SECRET_KEY"] = "test-only-signing-key-for-api-test-suite-2026"

from app.database import Base, get_db
from app.config import Settings
from app.main import app
from app.models import Category, MenuItem, MenuItemExtra, RestaurantSettings, User
from app.schemas import (
    ExtraInput,
    MenuItemInput,
    MenuItemPatch,
    OrderCreate,
    RegisterRequest,
    ReservationCreate,
)
from app.security import hash_password
from seed import seed_data

RESTAURANT_TIMEZONE = ZoneInfo("Africa/Cairo")


@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    Base.metadata.create_all(bind=engine)

    with TestingSessionLocal() as db:
        db.add(
            RestaurantSettings(
                id=1,
                data=json.dumps(
                    {
                        "restaurantName": "Test Restaurant",
                        "currency": "USD",
                        "openingHours": {"open": "08:00", "close": "23:59"},
                        "sizeMultipliers": {"small": 0.7, "medium": 1, "large": 1.2},
                        "reservation": {"minPartySize": 1, "maxPartySize": 10},
                        "orderStatuses": ["received", "preparing", "ready", "picked_up", "cancelled"],
                        "reservationStatuses": ["pending", "confirmed", "cancelled"],
                    }
                ),
            )
        )
        db.add_all(
            [
                Category(id=1, name="Test category"),
                MenuItem(
                    id=1,
                    category_id=1,
                    name="Test dish",
                    base_price=10,
                    available_sizes='["medium"]',
                    is_vegetarian=False,
                    is_available=True,
                    extras=[MenuItemExtra(name="Cheese", price=1.5)],
                ),
                User(
                    id=1,
                    name="Customer",
                    email="customer@example.com",
                    password_hash=hash_password("Test@123"),
                    role="customer",
                ),
                User(
                    id=2,
                    name="Admin",
                    email="admin@example.com",
                    password_hash=hash_password("Admin@123"),
                    role="admin",
                ),
                User(
                    id=3,
                    name="Another customer",
                    email="another@example.com",
                    password_hash=hash_password("Other@123"),
                    role="customer",
                ),
            ]
        )
        db.commit()

    def override_get_db():
        with TestingSessionLocal() as db:
            yield db

    app.dependency_overrides[get_db] = override_get_db
    test_client = TestClient(app)
    try:
        yield test_client
    finally:
        test_client.close()
        app.dependency_overrides.pop(get_db, None)
        Base.metadata.drop_all(bind=engine)
        engine.dispose()


def login(client, email, password):
    response = client.post(
        "/auth/login", json={"email": email, "password": password}
    )
    assert response.status_code == 200
    return response.json()


def test_settings_reject_sample_signing_key():
    with pytest.raises(ValidationError):
        Settings(_env_file=None, secret_key="change-me-to-a-long-random-string")


def test_settings_require_a_long_signing_key():
    with pytest.raises(ValidationError):
        Settings(_env_file=None, secret_key="too-short")


@pytest.mark.parametrize(
    ("schema", "payload"),
    [
        (
            RegisterRequest,
            {"name": "  \t ", "email": "user@example.com", "password": ""},
        ),
        (ExtraInput, {"name": "  \t ", "price": 1}),
        (MenuItemInput, {"name": "  \t ", "basePrice": 1, "categoryId": 1}),
        (MenuItemPatch, {"name": "  \t "}),
    ],
)
def test_required_names_reject_whitespace_only_values(schema, payload):
    with pytest.raises(ValidationError) as error:
        schema.model_validate(payload)

    assert any(issue["loc"] == ("name",) for issue in error.value.errors())


@pytest.mark.parametrize("party_size", [1, 10])
def test_reservation_accepts_party_size_boundaries(party_size):
    reservation = ReservationCreate.model_validate(
        {
            "date": datetime.now(RESTAURANT_TIMEZONE).date() + timedelta(days=1),
            "time": "18:30",
            "partySize": party_size,
        }
    )

    assert reservation.partySize == party_size


@pytest.mark.parametrize("reservation_time", ["18:30:00", "18:30+02:00", "24:00"])
def test_reservation_requires_local_hh_mm_time(client, reservation_time):
    customer = login(client, "customer@example.com", "Test@123")

    response = client.post(
        "/reservations",
        headers={"Authorization": f"Bearer {customer['accessToken']}"},
        json={
            "date": (datetime.now(RESTAURANT_TIMEZONE).date() + timedelta(days=1)).isoformat(),
            "time": reservation_time,
            "partySize": 2,
        },
    )

    assert response.status_code == 422
    assert any(
        issue["loc"] == ["body", "time"] for issue in response.json()["detail"]
    )


def test_reservation_rejects_past_time_today(client, monkeypatch):
    class FixedDateTime(datetime):
        @classmethod
        def now(cls, tz=None):
            return cls(2030, 1, 1, 12, 0, tzinfo=tz)

    monkeypatch.setattr("app.routers.reservations.datetime", FixedDateTime)
    monkeypatch.setattr(
        "app.routers.reservations.load_settings",
        lambda *_args: {"openingHours": {"open": "00:00", "close": "23:59"}},
    )
    customer = login(client, "customer@example.com", "Test@123")

    response = client.post(
        "/reservations",
        headers={"Authorization": f"Bearer {customer['accessToken']}"},
        json={
            "date": "2030-01-01",
            "time": "11:59",
            "partySize": 2,
        },
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Choose a future reservation time"


@pytest.mark.parametrize("party_size", [0, 11, 12])
def test_reservation_rejects_party_size_outside_allowed_range(party_size):
    with pytest.raises(ValidationError) as error:
        ReservationCreate.model_validate(
            {
                "date": datetime.now(RESTAURANT_TIMEZONE).date() + timedelta(days=1),
                "time": "18:30",
                "partySize": party_size,
            }
        )

    assert any(issue["loc"] == ("partySize",) for issue in error.value.errors())


@pytest.mark.parametrize(
    ("schema", "payload"),
    [
        (
            RegisterRequest,
            {
                "name": "Example Customer",
                "email": "customer@example.com",
                "password": "",
                "phone": "not-a-phone",
            },
        ),
        (
            ReservationCreate,
            {
                "date": datetime.now(RESTAURANT_TIMEZONE).date() + timedelta(days=1),
                "time": "18:30",
                "partySize": 2,
                "phone": "not-a-phone",
            },
        ),
    ],
)
def test_optional_phone_fields_reject_invalid_formats(schema, payload):
    with pytest.raises(ValidationError) as error:
        schema.model_validate(payload)

    assert any(issue["loc"] == ("phone",) for issue in error.value.errors())


@pytest.mark.parametrize(
    ("schema", "payload"),
    [
        (
            MenuItemInput,
            {
                "name": "Test dish",
                "basePrice": 1,
                "categoryId": 1,
                "extras": [
                    {"name": "Extra Cheese", "price": 1},
                    {"name": " extra cheese ", "price": 2},
                ],
            },
        ),
        (
            MenuItemPatch,
            {
                "extras": [
                    {"name": "Extra Cheese", "price": 1},
                    {"name": " extra cheese ", "price": 2},
                ]
            },
        ),
    ],
)
def test_menu_schemas_reject_duplicate_extra_names(schema, payload):
    with pytest.raises(ValidationError) as error:
        schema.model_validate(payload)

    assert any(issue["loc"] == ("extras",) for issue in error.value.errors())


@pytest.mark.parametrize(
    "payment_details",
    [
        {"card": {"number": ""}},
        {"paymentDetails": {"number": ""}},
        {"paymentDetails": {"security_code": ""}},
    ],
)
def test_order_rejects_nested_card_objects(payment_details):
    payload = {
        "pickupTime": "2030-01-01T18:30:00",
        "paymentMethod": "card_demo",
        "items": [{"menuItemId": 1, "quantity": 1}],
        **payment_details,
    }

    with pytest.raises(ValidationError):
        OrderCreate.model_validate(payload)


def test_app_lifespan_creates_database_tables(monkeypatch):
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    monkeypatch.setattr("app.main.engine", engine)

    try:
        with TestClient(app) as test_client:
            response = test_client.get("/health")

        assert response.status_code == 200
        assert set(inspect(engine).get_table_names()) == {
            "categories",
            "menu_item_extras",
            "menu_items",
            "order_items",
            "orders",
            "reservations",
            "restaurant_settings",
            "users",
        }
    finally:
        engine.dispose()


def test_sql_schema_matches_model_structure():
    schema_path = Path(__file__).resolve().parents[1] / "schema.sql"
    schema_source = schema_path.read_text(encoding="utf-8")
    model_tables = Base.metadata.tables

    with sqlite3.connect(":memory:") as connection:
        connection.executescript(schema_source)
        schema_tables = {
            row[0]
            for row in connection.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table' "
                "AND name NOT LIKE 'sqlite_%'"
            )
        }
        assert schema_tables == set(model_tables)

        for table_name, model_table in model_tables.items():
            schema_columns = {
                row[1] for row in connection.execute(f'PRAGMA table_info("{table_name}")')
            }
            assert schema_columns == set(model_table.columns.keys())

            schema_foreign_keys = {
                (row[3], row[2], row[4], row[6].upper())
                for row in connection.execute(f'PRAGMA foreign_key_list("{table_name}")')
            }
            model_foreign_keys = {
                (
                    foreign_key.parent.name,
                    foreign_key.column.table.name,
                    foreign_key.column.name,
                    (foreign_key.ondelete or "NO ACTION").upper(),
                )
                for foreign_key in model_table.foreign_keys
            }
            assert schema_foreign_keys == model_foreign_keys

        schema_indexes = {
            row[0]
            for row in connection.execute(
                "SELECT name FROM sqlite_master WHERE type = 'index' "
                "AND name NOT LIKE 'sqlite_%'"
            )
        }

    normalize = lambda value: re.sub(r"\s+", " ", value).strip().casefold()
    schema_ddl = re.sub(r"--.*?$", "", schema_source, flags=re.MULTILINE)
    schema_check_count = len(
        re.findall(r"\bCHECK\s*\(", schema_ddl, flags=re.IGNORECASE)
    )
    model_checks = {
        normalize(str(constraint.sqltext))
        for table in model_tables.values()
        for constraint in table.constraints
        if isinstance(constraint, CheckConstraint)
    }
    normalized_schema_ddl = normalize(schema_ddl)
    model_indexes = {
        index.name for table in model_tables.values() for index in table.indexes
    }
    assert schema_check_count == len(model_checks)
    assert all(check in normalized_schema_ddl for check in model_checks)
    assert schema_indexes == model_indexes


def test_seed_data_can_run_twice_without_duplicate_rows(tmp_path, monkeypatch):
    seed_file = tmp_path / "seed.json"
    seed_file.write_text(
        json.dumps(
            {
                "categories": [{"id": 1, "name": "Test category"}],
                "menuItems": [
                    {
                        "id": 1,
                        "categoryId": 1,
                        "name": "Test dish",
                        "basePrice": 10,
                        "availableSizes": ["medium"],
                        "extras": [{"name": "Cheese", "price": 1}],
                    }
                ],
                "users": [
                    {
                        "id": 1,
                        "name": "Test customer",
                        "email": "test@example.com",
                        "password": "test-password",
                        "role": "customer",
                    }
                ],
                "orders": [],
                "orderItems": [],
                "reservations": [],
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr("seed.MOCK_DB_PATH", seed_file)
    engine = create_engine("sqlite://")
    Base.metadata.create_all(bind=engine)
    TestSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

    try:
        with TestSessionLocal() as db:
            seed_data(db)
            seed_data(db)

            assert db.scalar(select(func.count()).select_from(Category)) == 1
            assert db.scalar(select(func.count()).select_from(MenuItem)) == 1
            assert db.scalar(select(func.count()).select_from(MenuItemExtra)) == 1
            assert db.scalar(select(func.count()).select_from(User)) == 1
    finally:
        engine.dispose()


def test_login_returns_safe_user_and_token(client):
    result = login(client, "customer@example.com", "Test@123")

    assert result["accessToken"]
    assert result["tokenType"] == "bearer"
    assert result["user"] == {
        "id": 1,
        "name": "Customer",
        "email": "customer@example.com",
        "phone": None,
        "role": "customer",
    }
    assert "password" not in result
    assert "password_hash" not in result


def test_login_rejects_invalid_password(client):
    response = client.post(
        "/auth/login",
        json={"email": "customer@example.com", "password": "wrong-password"},
    )

    assert response.status_code == 401


def test_protected_endpoint_requires_authentication(client):
    response = client.get("/orders")

    assert response.status_code == 401


def test_customer_cannot_create_menu_item(client):
    result = login(client, "customer@example.com", "Test@123")

    response = client.post(
        "/menu",
        headers={"Authorization": f"Bearer {result['accessToken']}"},
        json={"name": "Test dish", "basePrice": 10, "categoryId": 1},
    )

    assert response.status_code == 403


def test_admin_can_create_menu_item(client):
    result = login(client, "admin@example.com", "Admin@123")

    response = client.post(
        "/menu",
        headers={"Authorization": f"Bearer {result['accessToken']}"},
        json={"name": "Test dish", "basePrice": 10, "categoryId": 1},
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Test dish"
    assert response.json()["categoryId"] == 1


def test_order_price_is_computed_from_menu_data(client):
    result = login(client, "customer@example.com", "Test@123")

    response = client.post(
        "/orders",
        headers={"Authorization": f"Bearer {result['accessToken']}"},
        json={
            "userId": 2,
            "pickupTime": "2030-01-01T18:30:00",
            "paymentMethod": "cash",
            "subtotal": 0,
            "total": 0,
            "items": [
                {
                    "menuItemId": 1,
                    "quantity": 2,
                    "size": "medium",
                    "extras": ["Cheese"],
                }
            ],
        },
    )

    assert response.status_code == 201
    order = response.json()
    assert order["userId"] == 1
    assert order["subtotal"] == 23
    assert order["total"] == 23
    assert order["items"][0]["price"] == 11.5


def test_order_accepts_current_minute_pickup_time(client, monkeypatch):
    monkeypatch.setattr(
        "app.routers.orders.load_settings",
        lambda *_args: {
            "openingHours": {"open": "00:00", "close": "23:59"},
            "sizeMultipliers": {"small": 0.7, "medium": 1, "large": 1.2},
        },
    )
    result = login(client, "customer@example.com", "Test@123")
    current_minute_pickup = (
        datetime.now(RESTAURANT_TIMEZONE)
        .replace(second=0, microsecond=0)
        .strftime("%Y-%m-%dT%H:%M:%S")
    )

    response = client.post(
        "/orders",
        headers={"Authorization": f"Bearer {result['accessToken']}"},
        json={
            "pickupTime": current_minute_pickup,
            "paymentMethod": "cash",
            "items": [{"menuItemId": 1, "quantity": 1, "size": "medium"}],
        },
    )

    assert response.status_code == 201


def test_order_rejects_pickup_time_in_the_past(client):
    result = login(client, "customer@example.com", "Test@123")
    past_pickup = (
        datetime.now(RESTAURANT_TIMEZONE).replace(second=0, microsecond=0)
        - timedelta(minutes=1)
    ).isoformat()

    response = client.post(
        "/orders",
        headers={"Authorization": f"Bearer {result['accessToken']}"},
        json={
            "pickupTime": past_pickup,
            "paymentMethod": "cash",
            "items": [{"menuItemId": 1, "quantity": 1, "size": "medium"}],
        },
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Pickup time cannot be in the past"


def test_order_rejects_pickup_time_outside_opening_hours(client, monkeypatch):
    monkeypatch.setattr(
        "app.routers.orders.load_settings",
        lambda *_args: {"openingHours": {"open": "10:00", "close": "18:00"}},
    )
    result = login(client, "customer@example.com", "Test@123")

    response = client.post(
        "/orders",
        headers={"Authorization": f"Bearer {result['accessToken']}"},
        json={
            "pickupTime": "2030-01-01T09:59:00",
            "paymentMethod": "cash",
            "items": [{"menuItemId": 1, "quantity": 1, "size": "medium"}],
        },
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Choose a pickup time within opening hours"


def test_order_rejects_unavailable_dish(client):
    result = login(client, "customer@example.com", "Test@123")

    response = client.post(
        "/orders",
        headers={"Authorization": f"Bearer {result['accessToken']}"},
        json={
            "pickupTime": "2030-01-01T18:30:00",
            "paymentMethod": "cash",
            "items": [
                {"menuItemId": 9999, "quantity": 1, "size": "medium", "extras": []}
            ],
        },
    )

    assert response.status_code == 400


def test_order_rejects_unsupported_size(client):
    result = login(client, "customer@example.com", "Test@123")

    response = client.post(
        "/orders",
        headers={"Authorization": f"Bearer {result['accessToken']}"},
        json={
            "pickupTime": "2030-01-01T18:30:00",
            "paymentMethod": "cash",
            "items": [
                {"menuItemId": 1, "quantity": 1, "size": "large", "extras": []}
            ],
        },
    )

    assert response.status_code == 400


def test_order_rejects_card_details(client):
    result = login(client, "customer@example.com", "Test@123")

    response = client.post(
        "/orders",
        headers={"Authorization": f"Bearer {result['accessToken']}"},
        json={
            "pickupTime": "2030-01-01T18:30:00",
            "paymentMethod": "card_demo",
            "cardNumber": "4111111111111111",
            "items": [
                {"menuItemId": 1, "quantity": 1, "size": "medium", "extras": []}
            ],
        },
    )

    assert response.status_code == 422


def test_customer_cannot_read_another_customers_order(client):
    first_customer = login(client, "customer@example.com", "Test@123")
    created = client.post(
        "/orders",
        headers={"Authorization": f"Bearer {first_customer['accessToken']}"},
        json={
            "pickupTime": "2030-01-01T18:30:00",
            "paymentMethod": "cash",
            "items": [
                {"menuItemId": 1, "quantity": 1, "size": "medium", "extras": []}
            ],
        },
    )
    second_customer = login(client, "another@example.com", "Other@123")

    response = client.get(
        f"/orders/{created.json()['id']}",
        headers={"Authorization": f"Bearer {second_customer['accessToken']}"},
    )

    assert created.status_code == 201
    assert response.status_code == 403


def test_customer_cannot_advance_order_status(client):
    customer = login(client, "customer@example.com", "Test@123")
    headers = {"Authorization": f"Bearer {customer['accessToken']}"}
    created = client.post(
        "/orders",
        headers=headers,
        json={
            "pickupTime": "2030-01-01T18:30:00",
            "paymentMethod": "cash",
            "items": [{"menuItemId": 1, "quantity": 1, "size": "medium", "extras": []}],
        },
    )

    response = client.patch(
        f"/orders/{created.json()['id']}/status",
        headers=headers,
        json={"status": "preparing"},
    )

    assert created.status_code == 201
    assert response.status_code == 403


def test_admin_advances_order_one_step_at_a_time(client):
    customer = login(client, "customer@example.com", "Test@123")
    created = client.post(
        "/orders",
        headers={"Authorization": f"Bearer {customer['accessToken']}"},
        json={
            "pickupTime": "2030-01-01T18:30:00",
            "paymentMethod": "cash",
            "items": [{"menuItemId": 1, "quantity": 1, "size": "medium", "extras": []}],
        },
    )
    admin = login(client, "admin@example.com", "Admin@123")
    headers = {"Authorization": f"Bearer {admin['accessToken']}"}
    order_id = created.json()["id"]

    next_step = client.patch(
        f"/orders/{order_id}/status", headers=headers, json={"status": "preparing"}
    )
    skipped_step = client.patch(
        f"/orders/{order_id}/status", headers=headers, json={"status": "picked_up"}
    )

    assert created.status_code == 201
    assert next_step.status_code == 200
    assert next_step.json()["status"] == "preparing"
    assert skipped_step.status_code == 409


def test_reservation_update_checks_owner_and_admin_role(client):
    customer = login(client, "customer@example.com", "Test@123")
    created = client.post(
        "/reservations",
        headers={"Authorization": f"Bearer {customer['accessToken']}"},
        json={
            "date": (datetime.now(RESTAURANT_TIMEZONE).date() + timedelta(days=1)).isoformat(),
            "time": "18:00",
            "partySize": 2,
        },
    )
    other_customer = login(client, "another@example.com", "Other@123")
    reservation_id = created.json()["id"]

    forbidden = client.patch(
        f"/reservations/{reservation_id}",
        headers={"Authorization": f"Bearer {other_customer['accessToken']}"},
        json={"status": "confirmed"},
    )
    admin = login(client, "admin@example.com", "Admin@123")
    confirmed = client.patch(
        f"/reservations/{reservation_id}",
        headers={"Authorization": f"Bearer {admin['accessToken']}"},
        json={"status": "confirmed"},
    )

    assert created.status_code == 201
    assert forbidden.status_code == 403
    assert confirmed.status_code == 200
    assert confirmed.json()["status"] == "confirmed"


def test_menu_update_and_delete_require_admin(client):
    customer = login(client, "customer@example.com", "Test@123")
    admin = login(client, "admin@example.com", "Admin@123")
    customer_headers = {"Authorization": f"Bearer {customer['accessToken']}"}
    admin_headers = {"Authorization": f"Bearer {admin['accessToken']}"}

    forbidden = client.patch(
        "/menu/1", headers=customer_headers, json={"isAvailable": False}
    )
    updated = client.patch(
        "/menu/1", headers=admin_headers, json={"isAvailable": False}
    )
    deleted = client.delete("/menu/1", headers=admin_headers)

    assert forbidden.status_code == 403
    assert updated.status_code == 200
    assert updated.json()["isAvailable"] is False
    assert deleted.status_code == 204


def test_reservation_rejects_past_date(client):
    result = login(client, "customer@example.com", "Test@123")
    yesterday = (
        datetime.now(RESTAURANT_TIMEZONE).date() - timedelta(days=1)
    ).isoformat()

    response = client.post(
        "/reservations",
        headers={"Authorization": f"Bearer {result['accessToken']}"},
        json={"date": yesterday, "time": "18:00", "partySize": 2},
    )

    assert response.status_code == 400


def test_reservation_rejects_duplicate_pending_booking(client):
    result = login(client, "customer@example.com", "Test@123")
    headers = {"Authorization": f"Bearer {result['accessToken']}"}
    payload = {
        "date": (
            datetime.now(RESTAURANT_TIMEZONE).date() + timedelta(days=1)
        ).isoformat(),
        "time": "18:00",
        "partySize": 2,
    }

    first = client.post("/reservations", headers=headers, json=payload)
    second = client.post("/reservations", headers=headers, json=payload)

    assert first.status_code == 201
    assert first.json()["status"] == "pending"
    assert second.status_code == 409


def test_reservation_rejects_time_outside_opening_hours(client):
    result = login(client, "customer@example.com", "Test@123")

    response = client.post(
        "/reservations",
        headers={"Authorization": f"Bearer {result['accessToken']}"},
        json={
            "date": (
                datetime.now(RESTAURANT_TIMEZONE).date() + timedelta(days=1)
            ).isoformat(),
            "time": "07:00",
            "partySize": 2,
        },
    )

    assert response.status_code == 400


def test_seeded_test_domain_accounts_can_register_and_login(client):
    register_res = client.post(
        "/auth/register",
        json={
            "name": "Demo Guest",
            "email": "guest@example.test",
            "password": "GuestPassword123",
            "phone": "01012345678",
        },
    )
    assert register_res.status_code == 201
    assert register_res.json()["user"]["email"] == "guest@example.test"

    login_res = client.post(
        "/auth/login",
        json={"email": "guest@example.test", "password": "GuestPassword123"},
    )
    assert login_res.status_code == 200
    assert login_res.json()["user"]["email"] == "guest@example.test"
