from sqlalchemy.orm import Session
from sqlalchemy import select
from .models import User
from .schemas import UserCreate
from .security import hash_password


def get_user_by_email(db: Session, email: str) -> User | None:
    stmt = select(User).where(User.email == email)
    return db.scalars(stmt).first()


def create_user(db: Session, payload: UserCreate) -> User:
    user = User(
        email=payload.email.lower().strip(),
        hashed_password=hash_password(payload.password),
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
