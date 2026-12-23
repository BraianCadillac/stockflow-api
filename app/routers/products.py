from fastapi import APIRouter, Depends, HTTPException

from pydantic import BaseModel, Field

from sqlalchemy.orm import Session

from sqlalchemy import select
from app.models import Product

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

@router.get("/products", response_model=list[ProductResponse])
def get_products(db: Session = Depends(get_db)):
    statement = select(Product)
    result    = db.execute(statement)
    products  = result.scalars().all()

    return products


@router.get("/products/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    statement = select(Product).where(Product.id == product_id)
    result = db.execute(statement)                                  #ejecuta la consulta utilizando la sesión de sqlalchemy
    product = result.scalar_one_or_none()                           #encuentra el producto o una excepcion HTTP
    if product is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return product

@router.post("/products", status_code=201, response_model=ProductResponse)
def create_product(product: ProductCreate):
    return {
        "id": 3,
        "name": product.name,
        "sku": product.sku,
        "sale_price": product.sale_price,
        "stock_current": product.stock_current
    }