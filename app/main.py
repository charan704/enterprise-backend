from fastapi import FastAPI

from app.employee_package.routes import router as employee_router
from app.product_package.routes import router as product_router
from app.order_package.routes import router as order_router

app = FastAPI(title="Enterprise Backend")

app.include_router(employee_router)
app.include_router(product_router)
app.include_router(order_router)


@app.get("/")
def home():
    return {"message": "Enterprise Backend Running"}