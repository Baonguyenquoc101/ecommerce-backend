# tests/test_user_crud.py
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.core.database import SessionLocal
from app.schemas.user import UserCreate
from app.crud import user as crud_user
from sqlalchemy.exc import SQLAlchemyError


def test_user_crud():
    print("\n🚀 Starting CRUD User Test...\n")
    db = SessionLocal()
    try:
        # 1️⃣ Tạo user mới
        user_in = UserCreate(
            email="test@example.com",
            password="123456",
            full_name="Test User"
        )
        user = crud_user.create_user(db, user_in)
        print(f"✅ [CREATE] User created: ID={user.id}, Email={user.email}")

        # 2️⃣ Lấy user theo email
        fetched = crud_user.get_user_by_email(db, "test@example.com")
        print(f"✅ [READ] Get by email: ID={fetched.id}, Email={fetched.email}")

        # 3️⃣ Lấy user theo ID
        fetched_by_id = crud_user.get_user(db, user.id)
        print(f"✅ [READ] Get by ID: ID={fetched_by_id.id}, Email={fetched_by_id.email}")

        # 4️⃣ Lấy danh sách user
        users = crud_user.get_users(db, skip=0, limit=10)
        print(f"✅ [LIST] Users found: {[u.email for u in users]}")

        # 5️⃣ Cập nhật user
        updated = crud_user.update_user(db, user.id, {"full_name": "Updated User"})
        print(f"✅ [UPDATE] Updated user: ID={updated.id}, New Name={updated.full_name}")

        # 6️⃣ Xóa user
        deleted = crud_user.delete_user(db, user.id)
        print(f"✅ [DELETE] Deleted user: ID={deleted.id}, Email={deleted.email}")

        # 7️⃣ Kiểm tra sau khi xóa
        check = crud_user.get_user(db, user.id)
        print(f"✅ [VERIFY] User exists after delete?: {check is not None}")

    except SQLAlchemyError as e:
        print("❌ Database error:", str(e))
        db.rollback()
    finally:
        db.close()
        print("\n🏁 CRUD User Test Finished.\n")


if __name__ == "__main__":
    test_user_crud()
