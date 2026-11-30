from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select

from backend.models.user import User
from backend.schemas.user import UserCreate, UserUpdate

from uuid import UUID




class EmailAlreadyExistsError(Exception):
    pass





def create_user(db: Session, user_data: UserCreate) -> User:
    new_user = User(
        email=user_data.email
    )

    db.add(new_user)

    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise EmailAlreadyExistsError from exc

    db.refresh(new_user)

    return new_user




def get_user(db: Session, user_id: UUID) -> User | None:
    return db.get(User, user_id)


def get_users(db: Session, limit: int, offset: int) -> list[User]:
    query = select(User).order_by(User.created_at, User.id).limit(limit).offset(offset)

    return db.scalars(query).all()



def update_user(db: Session, user_id: UUID, user_data: UserUpdate) -> User | None:
    user = db.get(User, user_id)

    if user is None:
        return None

    if "email" in user_data.model_fields_set:
        user.email = user_data.email

    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise EmailAlreadyExistsError from exc

    db.refresh(user)

    return user



def delete_user(db: Session, user_id: UUID) -> bool:
    user = db.get(User, user_id)

    if user is None:
        return False

    db.delete(user)
    db.commit()

    return True