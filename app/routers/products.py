from fastapi import APIRouter, Depends, HTTPException

from pydantic import BaseModel, Field, field_validator

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select

from app.models import Product, Category

from app.database import get_db

from decimal import Decimal



class ProductCreate(BaseModel):
    name: str           = Field(min_length=1)
    sku: str            = Field(min_length=1)
    sale_price: Decimal = Field(gt=0)
    stock_current: int  = Field(ge=0)
    category: str       = Field(min_length=1)
    minimum_stock: int  = Field(ge=0)


class ProductResponse(BaseModel):
    id: int
    name: str
    sku: str
    sale_price: Decimal
    stock_current: int


class ProductUpdate(BaseModel):
    sale_price: Decimal | None = Field(default=None, gt=0)
    stock_current: int  | None = Field(default=None, ge=0)
    minimum_stock: int  | None = Field(default=None, ge=0)

    @field_validator("sale_price", "stock_current", "minimum_stock")
    @classmethod
    def validate_not_null(cls, value):
        if value is None:
            raise ValueError("El campo no puede ser null")
        return value

router = APIRouter()

@router.get("/products", response_model=list[ProductResponse])
def get_products(db: Session = Depends(get_db)):
    statement = select(Product).where(Product.is_active.is_(True))
    result    = db.execute(statement)
    products  = result.scalars().all()

    return products


@router.get("/products/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    statement = select(Product).where(Product.id == product_id)
    result    = db.execute(statement)                                  #ejecuta la consulta utilizando la sesión de sqlalchemy
    product   = result.scalar_one_or_none()                           #encuentra el producto o una excepcion HTTP
    product_exists_validate(product)
    validate_inactive(product)
    return product

@router.post("/products", status_code=201, response_model=ProductResponse)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    statement_product  = select(Product).where(Product.sku == product.sku)
    result_product     = db.execute(statement_product)
    product_find       = result_product.scalar_one_or_none()
    product_duplicate_validate(product_find)
    statement_category = select(Category).where(Category.name == product.category)
    result_category    = db.execute(statement_category)
    category_find      = result_category.scalar_one_or_none()
    category_validate(category_find)
    inactive_validate(category_find)
    new_product        = Product(name=product.name, sku=product.sku, sale_price=product.sale_price, stock_current=product.stock_current, minimum_stock=product.minimum_stock, category_id=category_find.id)
    save_product(new_product, db)
    return new_product

def product_exists_validate(product):
    if product is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

def product_duplicate_validate(product):
    if product is not None:
        raise HTTPException(status_code=409, detail="El producto ya existe")
    
def category_validate(category):
    if category is None:
        raise HTTPException(status_code=404, detail="La categoria no existe")
    
def inactive_validate(category):
    if not category.is_active:
        raise HTTPException(status_code=409, detail="La categoria está inactiva")
    
def save_product(product, db):
    try:
        db.add(product)
        db.commit()
        db.refresh(product)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="No se pudo guardar el producto por un conflicto de integridad")

def product_update_validate(data):
    if not data:
        raise HTTPException(status_code=422, detail="No se enviaron campos para actualizar")

def apply_product_updates(data, product):
    for key, value in data.items():
        setattr(product, key, value)

def validate_inactive(product):
    if not product.is_active:
        raise HTTPException(status_code=409, detail="El producto se encuentra inactivo")

def validate_active(product):
    if product.is_active:
        raise HTTPException(status_code=409, detail="El producto se encuentra activo")

@router.patch("/products/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, product: ProductUpdate, db: Session = Depends(get_db)):
    statement_product = select(Product).where(Product.id == product_id)
    result_product    = db.execute(statement_product)
    product_find      = result_product.scalar_one_or_none()
    product_exists_validate(product_find)
    validate_inactive(product_find)

    data = product.model_dump(exclude_unset=True) #filtramos en un diccionario los campos que no son nulos

    product_update_validate(data)
    apply_product_updates(data, product_find)
    save_product(product_find, db)
    return product_find

@router.patch("/products/{product_id}/activate", response_model=ProductResponse)
def activate_product(product_id: int, db: Session = Depends(get_db)):
    statement      = select(Product).where(Product.id == product_id)
    result_product = db.execute(statement)
    product_find   = result_product.scalar_one_or_none()
    product_exists_validate(product_find)
    validate_active(product_find)
    product_find.is_active = True
    save_product(product_find, db)
    return product_find
    

@router.delete("/products/{product_id}", response_model=ProductResponse)
def deactivate_product(product_id: int, db: Session = Depends(get_db)):
    statement_product = select(Product).where(Product.id == product_id)
    result_product    = db.execute(statement_product)
    product_find      = result_product.scalar_one_or_none()

    product_exists_validate(product_find)
    validate_inactive(product_find)

    product_find.is_active = False

    save_product(product_find, db)
    return product_find