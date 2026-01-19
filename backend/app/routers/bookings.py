from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import date
import app.crud as crud
import app.schemas as schemas
from app.database import get_db

router = APIRouter()

@router.post("/", response_model=schemas.Booking)
def create_booking(booking: schemas.BookingCreate, db: Session = Depends(get_db)):
    db_booking = crud.create_booking(db, booking)
    if db_booking is None:
        raise HTTPException(status_code=400, detail="Tavolo non disponibile per la data e l'orario selezionati")
    return db_booking

@router.get("/", response_model=List[schemas.Booking])
def read_bookings(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    bookings = crud.get_bookings(db, skip=skip, limit=limit)
    return bookings

@router.get("/{booking_id}", response_model=schemas.Booking)
def read_booking(booking_id: int, db: Session = Depends(get_db)):
    db_booking = crud.get_booking(db, booking_id)
    if db_booking is None:
        raise HTTPException(status_code=404, detail="Prenotazione non trovata")
    return db_booking

@router.get("/date/{booking_date}", response_model=List[schemas.Booking])
def read_bookings_by_date(booking_date: date, db: Session = Depends(get_db)):
    bookings = crud.get_bookings_by_date(db, booking_date)
    return bookings

@router.get("/customer/{customer_id}", response_model=List[schemas.Booking])
def read_bookings_by_customer(customer_id: int, db: Session = Depends(get_db)):
    bookings = crud.get_bookings_by_customer(db, customer_id)
    return bookings

@router.put("/{booking_id}", response_model=schemas.Booking)
def update_booking(booking_id: int, booking: schemas.BookingUpdate, db: Session = Depends(get_db)):
    db_booking = crud.update_booking(db, booking_id, booking)
    if db_booking is None:
        raise HTTPException(status_code=400, detail="Impossibile aggiornare la prenotazione")
    return db_booking

@router.delete("/{booking_id}")
def delete_booking(booking_id: int, db: Session = Depends(get_db)):
    success = crud.delete_booking(db, booking_id)
    if not success:
        raise HTTPException(status_code=404, detail="Prenotazione non trovata")
    return {"message": "Prenotazione cancellata con successo"}

@router.post("/check-availability", response_model=List[schemas.AvailableTable])
def check_availability(availability: schemas.AvailabilityCheck, db: Session = Depends(get_db)):
    available_tables = crud.get_available_tables(db, availability.date, availability.time, availability.guests)
    return available_tables