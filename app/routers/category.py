from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.schemas.category import CategoryCreate, CategoryRead
from app.crud import category as crud_category

router = APIRouter(prefix="/categories", tags=["Categories"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=CategoryRead)
def create_category(cat: CategoryCreate, db: Session = Depends(get_db)):
    return crud_category.create_category(db, cat)

@router.get("/", response_model=list[CategoryRead])
def list_categories(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud_category.get_categories(db, skip, limit)

@router.delete("/{cat_id}")
def delete_category(cat_id: int, db: Session = Depends(get_db)):
    cat = crud_category.delete_category(db, cat_id)
    if not cat:
        raise HTTPException(status_code=404, detail="Category not found")
    return {"deleted": cat_id}
