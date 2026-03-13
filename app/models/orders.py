from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.users import User
    from app.models.flowers import Flower

class Order(Base):
    __tablename__ = "orders"
    id : Mapped[int] = mapped_column(autoincrement=True, primary_key=True)
    user_id : Mapped[int] = mapped_column(ForeignKey("users.id"))
    flower_id : Mapped[int] = mapped_column(ForeignKey("flowers.id"))
    quantity : Mapped[int]
    total_price : Mapped[int]

    users: Mapped["User"] = relationship(back_populates="orders")
    flowers: Mapped["Flower"] = relationship(back_populates="order")