"""API tests for authentication and role-based access control."""

import pytest
from datetime import date, timedelta
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app
from app.models import Category, MenuItem, MenuItemExtra, User
from app.security import hash_password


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
                    email="customer@example.test",
                    password_hash=hash_password("Test@123"),
                    role="customer",
                ),
                User(
                    id=2,
                    name="Admin",
                    email="admin@example.test",
                    password_hash=hash_password("Admin@123"),
                    role="admin",
                ),
                User(
                    id=3,
                    name="Another customer",
                    email="another@example.test",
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


def test_login_returns_safe_user_and_token(client):
    result = login(client, "customer@example.test", "Test@123")

    assert result["accessToken"]
    assert result["tokenType"] == "bearer"
    assert result["user"] == {
        "id": 1,
        "name": "Customer",
        "email": "customer@example.test",
        "phone": None,
        "role": "customer",
    }
    assert "password" not in result
    assert "password_hash" not in result


def test_login_rejects_invalid_password(client):
    response = client.post(
        "/auth/login",
        json={"email": "customer@example.test", "password": "wrong-password"},
    )

    assert response.status_code == 401


def test_protected_endpoint_requires_authentication(client):
    response = client.get("/orders")

    assert response.status_code == 401


def test_customer_cannot_create_menu_item(client):
    result = login(client, "customer@example.test", "Test@123")

    response = client.post(
        "/menu",
        headers={"Authorization": f"Bearer {result['accessToken']}"},
        json={"name": "Test dish", "basePrice": 10, "categoryId": 1},
    )

    assert response.status_code == 403


def test_admin_can_create_menu_item(client):
    result = login(client, "admin@example.test", "Admin@123")

    response = client.post(
        "/menu",
        headers={"Authorization": f"Bearer {result['accessToken']}"},
        json={"name": "Test dish", "basePrice": 10, "categoryId": 1},
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Test dish"
    assert response.json()["categoryId"] == 1


def test_order_price_is_computed_from_menu_data(client):
    result = login(client, "customer@example.test", "Test@123")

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


def test_order_rejects_unavailable_dish(client):
    result = login(client, "customer@example.test", "Test@123")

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
    result = login(client, "customer@example.test", "Test@123")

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
    result = login(client, "customer@example.test", "Test@123")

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
    first_customer = login(client, "customer@example.test", "Test@123")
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
    second_customer = login(client, "another@example.test", "Other@123")

    response = client.get(
        f"/orders/{created.json()['id']}",
        headers={"Authorization": f"Bearer {second_customer['accessToken']}"},
    )

    assert created.status_code == 201
    assert response.status_code == 403


def test_reservation_rejects_past_date(client):
    result = login(client, "customer@example.test", "Test@123")
    yesterday = (date.today() - timedelta(days=1)).isoformat()

    response = client.post(
        "/reservations",
        headers={"Authorization": f"Bearer {result['accessToken']}"},
        json={"date": yesterday, "time": "18:00", "partySize": 2},
    )

    assert response.status_code == 400


def test_reservation_rejects_duplicate_pending_booking(client):
    result = login(client, "customer@example.test", "Test@123")
    headers = {"Authorization": f"Bearer {result['accessToken']}"}
    payload = {
        "date": (date.today() + timedelta(days=1)).isoformat(),
        "time": "18:00",
        "partySize": 2,
    }

    first = client.post("/reservations", headers=headers, json=payload)
    second = client.post("/reservations", headers=headers, json=payload)

    assert first.status_code == 201
    assert first.json()["status"] == "pending"
    assert second.status_code == 409


def test_reservation_rejects_time_outside_opening_hours(client):
    result = login(client, "customer@example.test", "Test@123")

    response = client.post(
        "/reservations",
        headers={"Authorization": f"Bearer {result['accessToken']}"},
        json={
            "date": (date.today() + timedelta(days=1)).isoformat(),
            "time": "07:00",
            "partySize": 2,
        },
    )

    assert response.status_code == 400
