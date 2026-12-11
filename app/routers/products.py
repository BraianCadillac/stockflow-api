from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from app.database import get_db

class ProductCreate(BaseModel):
    name: str = Field(min_length=1)
    sku: str = Field(min_length=1)
    sale_price: float = Field(gt=0)
    stock_current: int = Field(ge=0)


class ProductResponse(BaseModel):
    id: int
    name: str
    sku: str
    sale_price: float
    stock_current: int


router = APIRouter()

@router.get("/products")
def get_products(db: Session = Depends(get_db)):
    return [
        {
            "id": 1,
            "name": "Teclado mecánico",
            "sku": "TEC-001",
            "sale_price": 45000.00,
            "stock_current": 16
        },
        {
            "id": 2,
            "name": "Mouse inalámbrico",
            "sku": "MOU-001",
            "sale_price": 18000.00,
            "stock_current": 25
        }
    ]


@router.get("/products/{product_id}")
def get_product(product_id: int):
    return {
        "id": product_id,
        "name": "Teclado mecánico",
        "sku": "TEC-001",
        "sale_price": 45000.00,
        "stock_current": 16
    }

@router.post("/products", status_code=201, response_model=ProductResponse)
def create_product(product: ProductCreate):
    return {
        "id": 3,
        "name": product.name,
        "sku": product.sku,
        "sale_price": product.sale_price,
        "stock_current": product.stock_current
    }