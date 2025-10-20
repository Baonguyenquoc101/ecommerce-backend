from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate, UserBase
from app.core.security import hash_password

# Lấy user theo email
def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

# Lấy user theo id
def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()

# Lấy danh sách user (có phân trang)
def get_users(db: Session, skip: int = 0, limit: int = 10):
    return db.query(User).offset(skip).limit(limit).all()

# Tạo user mới
def create_user(db: Session, user: UserCreate):
    db_user = User(
        email=user.email,
        full_name=user.full_name,
        hashed_password=hash_password(user.password)  # ✅ hash password here
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# Cập nhật user
def update_user(db: Session, user_id: int, update_data: dict):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        return None
    for key, value in update_data.items():
        if hasattr(db_user, key):
            setattr(db_user, key, value)
    db.commit()
    db.refresh(db_user)
    return db_user


# Xóa user
def delete_user(db: Session, user_id: int):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        return None

    db.delete(db_user)
    db.commit()
    return db_user
