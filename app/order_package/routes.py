from fastapi import APIRouter
from app.order_package.models import Order
from app.order_package.service import (
    get_all_orders,
    add_order
)

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.get("/")
def get_orders():
    return get_all_orders()


@router.post("/")
def create_order(order: Order):
    return add_order(order.dict())