"""SQLAlchemy models mapped to the SQLite schema."""

from sqlalchemy import CheckConstraint, Float, ForeignKey, Index, Integer, String, Text, func, text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    """Shared metadata used by the database setup and seed script."""


class RestaurantSettings(Base):
    __tablename__ = "restaurant_settings"
    __table_args__ = (CheckConstraint("id = 1", name="ck_restaurant_settings_singleton"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, default=1, autoincrement=False)
    data: Mapped[str] = mapped_column(Text, nullable=False)


class User(Base):
    __tablename__ = "users"
    __table_args__ = (
        CheckConstraint("role IN ('customer', 'admin')", name="ck_users_role"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String, nullable=False)
    phone: Mapped[str | None] = mapped_column(String)
    role: Mapped[str] = mapped_column(
        String, nullable=False, default="customer", server_default="customer"
    )
    orders: Mapped[list["Order"]] = relationship(back_populates="user")
    reservations: Mapped[list["Reservation"]] = relationship(back_populates="user")


class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    name_ar: Mapped[str | None] = mapped_column(String)
    description: Mapped[str | None] = mapped_column(Text)
    image: Mapped[str | None] = mapped_column(String)
    menu_items: Mapped[list["MenuItem"]] = relationship(back_populates="category")


class MenuItem(Base):
    __tablename__ = "menu_items"
    __table_args__ = (
        CheckConstraint("base_price >= 0", name="ck_menu_items_base_price"),
        Index("idx_menu_items_category", "category_id"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"), nullable=False)
    name: Mapped[str] = mapped_column(String, nullable=False)
    name_ar: Mapped[str | None] = mapped_column(String)
    description: Mapped[str | None] = mapped_column(Text)
    description_ar: Mapped[str | None] = mapped_column(Text)
    base_price: Mapped[float] = mapped_column(Float, nullable=False)
    image: Mapped[str | None] = mapped_column(String)
    image_square: Mapped[str | None] = mapped_column(String)
    available_sizes: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        default='["small","medium","large"]',
        server_default='["small","medium","large"]',
    )
    is_vegetarian: Mapped[bool] = mapped_column(
        Integer, nullable=False, default=False, server_default="0"
    )
    is_available: Mapped[bool] = mapped_column(
        Integer, nullable=False, default=True, server_default="1"
    )
    category: Mapped[Category] = relationship(back_populates="menu_items")
    extras: Mapped[list["MenuItemExtra"]] = relationship(
        back_populates="menu_item", cascade="all, delete-orphan"
    )


class MenuItemExtra(Base):
    __tablename__ = "menu_item_extras"
    __table_args__ = (CheckConstraint("price >= 0", name="ck_menu_item_extras_price"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    menu_item_id: Mapped[int] = mapped_column(
        ForeignKey("menu_items.id", ondelete="CASCADE"), nullable=False
    )
    name: Mapped[str] = mapped_column(String, nullable=False)
    name_ar: Mapped[str | None] = mapped_column(String)
    price: Mapped[float] = mapped_column(Float, nullable=False)
    menu_item: Mapped[MenuItem] = relationship(back_populates="extras")


class Order(Base):
    __tablename__ = "orders"
    __table_args__ = (
        CheckConstraint("payment_method IN ('cash', 'card_demo')", name="ck_orders_payment"),
        CheckConstraint(
            "status IN ('received', 'preparing', 'ready', 'picked_up', 'cancelled')",
            name="ck_orders_status",
        ),
        Index("idx_orders_user", "user_id"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    pickup_time: Mapped[str] = mapped_column(Text, nullable=False)
    payment_method: Mapped[str] = mapped_column(String, nullable=False)
    subtotal: Mapped[float] = mapped_column(Float, nullable=False)
    total: Mapped[float] = mapped_column(Float, nullable=False)
    status: Mapped[str] = mapped_column(
        String, nullable=False, default="received", server_default="received"
    )
    created_at: Mapped[str] = mapped_column(
        Text, nullable=False, server_default=func.datetime("now")
    )
    user: Mapped[User] = relationship(back_populates="orders")
    items: Mapped[list["OrderItem"]] = relationship(
        back_populates="order", cascade="all, delete-orphan"
    )


class OrderItem(Base):
    __tablename__ = "order_items"
    __table_args__ = (
        CheckConstraint("quantity > 0", name="ck_order_items_quantity"),
        CheckConstraint("size IN ('small', 'medium', 'large')", name="ck_order_items_size"),
        Index("idx_order_items_order", "order_id"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.id", ondelete="CASCADE"), nullable=False
    )
    menu_item_id: Mapped[int | None] = mapped_column(
        ForeignKey("menu_items.id", ondelete="SET NULL")
    )
    name: Mapped[str] = mapped_column(String, nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    size: Mapped[str] = mapped_column(
        String, nullable=False, default="medium", server_default="medium"
    )
    extras: Mapped[str | None] = mapped_column(Text)
    price: Mapped[float] = mapped_column(Float, nullable=False)
    order: Mapped[Order] = relationship(back_populates="items")


class Reservation(Base):
    __tablename__ = "reservations"
    __table_args__ = (
        CheckConstraint("party_size BETWEEN 1 AND 10", name="ck_reservations_party_size"),
        CheckConstraint(
            "status IN ('pending', 'confirmed', 'cancelled')", name="ck_reservations_status"
        ),
        Index("idx_reservations_user", "user_id"),
        Index(
            "idx_reservations_pending_user_time",
            "user_id",
            "date",
            "time",
            unique=True,
            sqlite_where=text("status = 'pending'"),
        ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    date: Mapped[str] = mapped_column(String, nullable=False)
    time: Mapped[str] = mapped_column(String, nullable=False)
    party_size: Mapped[int] = mapped_column(Integer, nullable=False)
    phone: Mapped[str | None] = mapped_column(String)
    note: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str] = mapped_column(
        String, nullable=False, default="pending", server_default="pending"
    )
    user: Mapped[User] = relationship(back_populates="reservations")
