from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta
import app.auth as auth
import app.schemas as schemas
import app.models as models
from app.database import get_db
import os

router = APIRouter()

@router.post("/login", response_model=schemas.Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    staff = auth.authenticate_staff(db, form_data.username, form_data.password)
    if not staff:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Username o password non corretti",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = auth.create_access_token(
        data={"sub": staff.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/me")
async def read_staff_me(current_staff: models.Staff = Depends(auth.get_current_staff)):
    return {"username": current_staff.username, "name": current_staff.name}

@router.post("/init")
def init_default_staff(db: Session = Depends(get_db)):
    existing = db.query(models.Staff).filter(models.Staff.username == "admin").first()
    if existing:
        return {"message": "Staff admin già esistente"}
    
    default_username = os.getenv("DEFAULT_STAFF_USERNAME", "admin")
    default_password = os.getenv("DEFAULT_STAFF_PASSWORD", "admin123")
    
    staff = models.Staff(
        username=default_username,
        hashed_password=auth.get_password_hash(default_password),
        name="Amministratore"
    )
    db.add(staff)
    db.commit()
    return {"message": f"Staff {default_username} creato con successo"}