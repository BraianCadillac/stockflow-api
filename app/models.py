from sqlalchemy import String, Text, Numeric, Integer, Boolean, DateTime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from decimal import Decimal
from datetime import datetime
from sqlalchemy import ForeignKey

class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int]                 = mapped_column(Integer, primary_key=True)
    sku: Mapped[str]                = mapped_column(String(50), unique=True)
    name: Mapped[str]               = mapped_column(String(150))
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    category_id: Mapped[int]        = mapped_column(Integer, ForeignKey("categories.id", ondelete="RESTRICT"))
    sale_price: Mapped[Decimal]     = mapped_column(Numeric(12, 2))
    stock_current: Mapped[int]      = mapped_column(Integer)
    minimum_stock: Mapped[int]      = mapped_column(Integer)
    is_active: Mapped[bool]         = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime]    = mapped_column(DateTime, default=datetime.now)
    updated_at: Mapped[datetime]    = mapped_column(DateTime, default=datetime.now, onupdate=datetime.now)


class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int]                  = mapped_column(Integer, primary_key=True)
    name: Mapped[str]                = mapped_column(String(100), nullable=False, unique=True)
    description : Mapped[str | None] = mapped_column(Text, nullable=True)
    is_active : Mapped[bool]         = mapped_column(Boolean, default=True)
    created_at : Mapped[datetime]    = mapped_column(DateTime, default=datetime.now)