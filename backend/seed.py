import os
import sys

# DEBUG: Xem Python đang đứng ở đâu
print(f"--- Current Directory: {os.getcwd()}")
print(f"--- Python Path: {sys.path[0]}")

try:
    from database import SessionLocal
    from models import User
    from passlib.context import CryptContext
except ImportError as e:
    print(f"❌ Vẫn lỗi Import: {e}")
    print("👉 Thử chạy lệnh: python -m seed (không có đuôi .py)")
    sys.exit(1)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def seed_users() -> None:
    db = SessionLocal()
    try:
        print("🚀 Đang kết nối Database...")
        for i in range(1, 6):
            email = f"user{i}@viral.ai"
            exists = db.query(User).filter(User.email == email).first()
            if not exists:
                new_user = User(
                    email=email,
                    hashed_password=pwd_context.hash(
                        str("password123")
                    ),  # Đảm bảo là string
                )
                db.add(new_user)
        db.commit()
        print("✅ Đã nạp thành công 5 user test (Pass: password123)")
    except Exception as e:
        print(f"❌ Lỗi thực thi: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_users()
