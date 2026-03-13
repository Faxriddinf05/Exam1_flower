from pydantic import BaseModel

class FlowerResponse(BaseModel):
    id : int
    name : str
    price : int
    description : str
    image : str

class FlowerCreate(BaseModel):
    name: str
    price: int
    description: str
    image: str

class FlowerUpdate(FlowerCreate):
    pass