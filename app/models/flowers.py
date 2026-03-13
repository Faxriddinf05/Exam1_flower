from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.orders import Order


class Flower(Base):
    __tablename__ = "flowers"
    id : Mapped[int] = mapped_column(autoincrement=True, primary_key=True)
    name : Mapped[str]
    price : Mapped[int]
    description : Mapped[str]
    image : Mapped[str]

    order: Mapped[List["Order"]] = relationship(back_populates="flowers")