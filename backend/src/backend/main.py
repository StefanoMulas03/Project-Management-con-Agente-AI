from fastapi import FastAPI, Depends, status, HTTPException, Query

from sqlalchemy.orm import Session
from sqlalchemy import text

from backend.core.config import settings
from backend.core.dependencies import get_db
from backend.schemas.user import UserCreate, UserResponse, UserUpdate
from backend.services import user_service
from backend.services.user_service import EmailAlreadyExistsError

from uuid import UUID




app = FastAPI(
    title=settings.app_name,
    description=settings.app_description,
    version=settings.app_version
)


@app.get("/")
def root():
    return {"message": "Project Management API"}


    
@app.get("/db-test")
def db_test(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT 1"))

    return {"database": result.scalar_one()}




@app.post("/users/test")
def test_user(user: UserCreate):
    return {
        "message": "Dati validi",
        "email": user.email
    }












@app.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    try:
        return user_service.create_user(db, user)
    except EmailAlreadyExistsError:
        raise HTTPException(
            status_code=409,
            detail="Questa email è già registrata"
        )





@app.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: UUID, db: Session = Depends(get_db)):
    user = user_service.get_user(db, user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="Utente non trovato"
        )

    return user
    




@app.get("/users", response_model=list[UserResponse])
def get_users(limit: int = Query(default=20, ge=1, le=100), offset: int = Query(default=0, ge=0), db: Session = Depends(get_db)):
    return user_service.get_users(db, limit, offset)





@app.patch("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: UUID, user_data: UserUpdate, db: Session = Depends(get_db)):
    try:
        user = user_service.update_user(db, user_id, user_data)
    except EmailAlreadyExistsError:
        raise HTTPException(
            status_code=409,
            detail="Questa email è già registrata"
        )

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="Utente non trovato"
        )

    return user



@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: UUID, db: Session = Depends(get_db)):
    deleted = user_service.delete_user(db, user_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Utente non trovato"
        )