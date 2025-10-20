from sqlalchemy.orm import Session
from app.models.category import Category
from app.schemas.category import CategoryCreate

def create_category(db: Session, cat: CategoryCreate):
    existing = db.query(Category).filter(Category.name == cat.name).first()
    if existing:
        return existing
    category = Category(**cat.model_dump())
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


def get_categories(db: Session, skip=0, limit=10):
    return db.query(Category).offset(skip).limit(limit).all()

def get_category(db: Session, cat_id: int):
    return db.query(Category).filter(Category.id == cat_id).first()

def delete_category(db: Session, cat_id: int):
    cat = get_category(db, cat_id)
    if cat:
        db.delete(cat)
        db.commit()
    return cat
