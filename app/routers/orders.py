from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.db.connection import get_db
from app.models.orders import Order
from app.models.flowers import Flower
from app.schemas.orders import OrderCreate, OrderUpdate

router = APIRouter(tags=["Orders"], prefix="/order_router")


@router.get("/")
def get_orders(db=Depends(get_db)):
    order_check = (select(Order).options(selectinload(Order.users),selectinload(Order.flowers)))
    return db.execute(order_check).scalars().all()


@router.post("/")
def create_order(data: OrderCreate, db=Depends(get_db)):
    new_order = Order(
        user_id=data.user_id,
        flower_id=data.flower_id,
        quantity=data.quantity,
        total_price=data.total_price
    )
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order


@router.put("/")
def update_order(order_id: int, data: OrderUpdate, db=Depends(get_db)):
    order = db.execute(select(Order).where(Order.id == order_id)).scalars().first()

    order.user_id = data.user_id
    order.flower_id = data.flower_id
    order.quantity = data.quantity
    order.total_price = data.total_price

    db.commit()
    db.refresh(order)
    return order


@router.delete("/")
def delete_order(order_id: int, db=Depends(get_db)):
    order = db.execute(select(Order).where(Order.id == order_id)).scalars().first()
    if not order:
        raise HTTPException(404, "Order not found")

    db.delete(order)
    db.commit()
    return {"message": "Order deleted successfully"}