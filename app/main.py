from fastapi import FastAPI
from app.routers.flowers import router as flower_router
from app.routers.users import router as user_router
from app.routers.orders import router as order_router

app = FastAPI(title="Flower shop", docs_url='/')

app.include_router(flower_router)
app.include_router(user_router)
app.include_router(order_router)