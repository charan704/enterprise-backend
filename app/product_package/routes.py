from fastapi import APIRouter
from app.product_package.models import Product
from app.product_package.service import (
    get_all_products,
    add_product
)

router = APIRouter(prefix="/products", tags=["Products"])


@router.get("/")
def get_products():
    return get_all_products()


@router.post("/")
def create_product(product: Product):
    return add_product(product.dict())