from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.schemas.product import ProductCreate, ProductRead, ProductUpdate
from app.crud import product as crud_product

router = APIRouter(prefix="/products", tags=["Products"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=ProductRead)
def create_product(prod: ProductCreate, db: Session = Depends(get_db)):
    return crud_product.create_product(db, prod)

@router.get("/", response_model=list[ProductRead])
def list_products(
    skip: int = 0,
    limit: int = 10,
    category_id: int = Query(None),
    min_price: float = Query(None),
    max_price: float = Query(None),
    search: str = Query(None),
    db: Session = Depends(get_db)
):
    return crud_product.get_products(db, skip, limit, category_id, min_price, max_price, search)

@router.get("/{prod_id}", response_model=ProductRead)
def get_product(prod_id: int, db: Session = Depends(get_db)):
    prod = crud_product.get_product(db, prod_id)
    if not prod:
        raise HTTPException(status_code=404, detail="Product not found")
    return prod

@router.put("/{prod_id}", response_model=ProductRead)
def update_product(prod_id: int, data: ProductUpdate, db: Session = Depends(get_db)):
    updated = crud_product.update_product(db, prod_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Product not found")
    return updated

@router.delete("/{prod_id}")
def delete_product(prod_id: int, db: Session = Depends(get_db)):
    deleted = crud_product.delete_product(db, prod_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"deleted": prod_id}
