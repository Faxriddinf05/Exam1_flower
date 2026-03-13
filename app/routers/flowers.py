from fastapi import APIRouter, Depends
from sqlalchemy import select
from app.db.connection import get_db
from app.models.flowers import Flower
from app.schemas.flowers import FlowerCreate, FlowerUpdate

router = APIRouter(tags=["Flowers"], prefix="/flower_router")

@router.get("/")
def get_flowers(db = Depends(get_db)):
    return db.execute(select(Flower)).scalars().all()

@router.post("/")
def add_flower(data: FlowerCreate, db = Depends(get_db)):
    new_flower = Flower(
        name = data.name,
        price = data.price,
        description = data.description,
        image = data.image
    )
    db.add(new_flower)
    db.commit()
    db.refresh(new_flower)
    return new_flower


@router.put("/")
def change_flower(flower_id:int, data: FlowerUpdate, db = Depends(get_db)):
    flower = db.execute(select(Flower).where(Flower.id == flower_id)).scalars().first()
    flower.name = data.name
    flower.price = data.price
    flower.description = data.description
    flower.image = data.image
    db.commit()
    db.refresh(flower)
    return flower

@router.delete("/")
def delete_flower(flower_id:int, db = Depends(get_db)):
    flower = db.execute(select(Flower).where(Flower.id == flower_id)).scalars().first()
    db.delete(flower)
    db.commit()
    return "Deleted"
