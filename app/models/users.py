from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.orders import Order


class User(Base):
    __tablename__ = "users"
    id : Mapped[int] = mapped_column(autoincrement=True, primary_key=True)
    full_name : Mapped[str]
    phone : Mapped[str]

    orders: Mapped[List["Order"]] = relationship(back_populates="users")