from pydantic import BaseModel

class OrderResponse(BaseModel):
    id : int
    user_id : int
    flower_id : int
    quantity : int
    total_price : int

class OrderCreate(BaseModel):
    user_id: int
    flower_id: int
    quantity: int
    total_price: int

class OrderUpdate(OrderCreate):
    pass