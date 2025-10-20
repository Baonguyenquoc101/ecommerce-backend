from sqlalchemy.orm import Session
from sqlalchemy import or_, and_
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate

def create_product(db: Session, prod: ProductCreate):
    product = Product(**prod.dict())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

def get_products(db: Session, skip=0, limit=10, category_id=None, min_price=None, max_price=None, search=None):
    query = db.query(Product)
    if category_id:
        query = query.filter(Product.category_id == category_id)
    if min_price:
        query = query.filter(Product.price >= min_price)
    if max_price:
        query = query.filter(Product.price <= max_price)
    if search:
        query = query.filter(Product.name.ilike(f"%{search}%"))
    return query.offset(skip).limit(limit).all()

def get_product(db: Session, prod_id: int):
    return db.query(Product).filter(Product.id == prod_id).first()

def update_product(db: Session, prod_id: int, data: ProductUpdate):
    prod = get_product(db, prod_id)
    if not prod:
        return None
    for field, value in data.dict(exclude_unset=True).items():
        setattr(prod, field, value)
    db.commit()
    db.refresh(prod)
    return prod

def delete_product(db: Session, prod_id: int):
    prod = get_product(db, prod_id)
    if prod:
        db.delete(prod)
        db.commit()
    return prod
