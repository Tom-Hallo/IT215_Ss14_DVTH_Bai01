from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.product import ProductCreate
from app.schemas.product import ProductUpdate

from app.services import product as service

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.get("/")
def get_all_products(db: Session = Depends(get_db)):

    return service.get_all_products(db)


@router.get("/{product_id}")
def get_product(product_id: int,
                db: Session = Depends(get_db)):

    product = service.get_product_by_id(product_id, db)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


@router.post("/")
def create_product(product: ProductCreate,
                   db: Session = Depends(get_db)):

    return service.create_product(product, db)


@router.put("/{product_id}")
def update_product(product_id: int,
                   product: ProductUpdate,
                   db: Session = Depends(get_db)):

    result = service.update_product(product_id, product, db)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return result


@router.delete("/{product_id}")
def delete_product(product_id: int,
                   db: Session = Depends(get_db)):

    result = service.delete_product(product_id, db)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {
        "message": "Delete successfully"
    }