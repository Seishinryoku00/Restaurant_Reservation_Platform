from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import app.crud as crud
import app.schemas as schemas
from app.database import get_db

router = APIRouter()

@router.post("/", response_model=schemas.Customer)
def create_customer(customer: schemas.CustomerCreate, db: Session = Depends(get_db)):
    db_customer = crud.get_customer_by_phone(db, customer.phone)
    if db_customer:
        raise HTTPException(status_code=400, detail="Cliente già registrato con questo numero di telefono")
    return crud.create_customer(db, customer)

@router.get("/{customer_id}", response_model=schemas.Customer)
def read_customer(customer_id: int, db: Session = Depends(get_db)):
    db_customer = crud.get_customer(db, customer_id)
    if db_customer is None:
        raise HTTPException(status_code=404, detail="Cliente non trovato")
    return db_customer

@router.get("/phone/{phone}", response_model=schemas.Customer)
def read_customer_by_phone(phone: str, db: Session = Depends(get_db)):
    db_customer = crud.get_customer_by_phone(db, phone)
    if db_customer is None:
        raise HTTPException(status_code=404, detail="Cliente non trovato")
    return db_customer