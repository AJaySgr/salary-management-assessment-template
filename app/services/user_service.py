from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class UserService:

    @staticmethod
    def hash_password(password: str) -> str:
        # Bcrypt limit: 72 bytes
        print("Password before hash:", password, "Bytes:", len(password.encode("utf-8")))
        truncated = password[:72]
        return pwd_context.hash(truncated)

    @staticmethod
    def create_user(db: Session, user_in: UserCreate):
        hashed_password = UserService.hash_password(user_in.password)
        user = User(full_name=user_in.full_name, email=user_in.email, password=hashed_password)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
