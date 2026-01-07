# from fastapi import APIRouter, Depends, HTTPException
# from sqlalchemy.orm import Session
# from app.schemas.user import UserCreate, UserOut
# from app.services.user_service import UserService
# from app.core.database import get_db

# router = APIRouter()

# @router.post("/", response_model=UserOut)
# async def create_user(user_in: UserCreate, db: Session = Depends(get_db)):
#     # existing_user = db.query(UserService).filter_by(email=user_in.email).first()
#     existing_user = db.query(UserService).filter(UserService.email == user_in.email).first()
#     if existing_user:
#         raise HTTPException(status_code=400, detail="Email already registered")
#     user = UserService.create_user(db, user_in)
#     return user

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.schemas.user import UserCreate, UserOut
from app.services.user_service import UserService
from app.core.database import get_db
from app.models.user import User  # ✅ MODEL, not service

router = APIRouter()


@router.post(
    "/",
    response_model=UserOut,
    status_code=status.HTTP_201_CREATED
)
def create_user(user_in: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user_in.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    user = UserService.create_user(db, user_in)
    return user
