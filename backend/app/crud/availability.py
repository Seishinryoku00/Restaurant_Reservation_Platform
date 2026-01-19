from sqlalchemy.orm import Session
from sqlalchemy import and_
from datetime import datetime, date, time, timedelta
import app.models as models
import app.schemas as schemas
from typing import Optional
import app.crud.customer as customer_crud

GIORNI_SETTIMANA = {
    0: "Lunedì", 1: "Martedì", 2: "Mercoledì", 3: "Giovedì",
    4: "Venerdì", 5: "Sabato", 6: "Domenica"
}


def check_table_availability(db: Session, table_id: int, booking_date: date, booking_time: time, exclude_booking_id: Optional[int] = None):
    time_buffer = timedelta(hours=2)
    booking_datetime = datetime.combine(booking_date, booking_time)
    start_time = (booking_datetime - time_buffer).time()
    end_time = (booking_datetime + time_buffer).time()
    
    query = db.query(models.Booking).filter(
        and_(
            models.Booking.table_id == table_id,
            models.Booking.date == booking_date,
            models.Booking.time >= start_time,
            models.Booking.time <= end_time,
            models.Booking.status.in_([models.BookingStatus.CONFERMATA, models.BookingStatus.IN_ATTESA])
        )
    )
    
    if exclude_booking_id:
        query = query.filter(models.Booking.id != exclude_booking_id)
    
    conflicting_bookings = query.all()
    return len(conflicting_bookings) == 0

def get_available_tables(db: Session, booking_date: date, booking_time: time, guests: int):
    all_tables = db.query(models.Table).filter(models.Table.capacity >= guests).all()
    available = []
    
    for table in all_tables:
        if check_table_availability(db, table.id, booking_date, booking_time):
            available.append(table)
    
    return available

def create_booking(db: Session, booking: schemas.BookingCreate):
    customer_id = booking.customer_id
    
    if not customer_id:
        existing_customer = customer_crud.get_customer_by_phone(db, booking.customer_phone)
        if existing_customer:
            customer_id = existing_customer.id
        else:
            new_customer = customer_crud.create_customer(db, schemas.CustomerCreate(
                name=booking.customer_name,
                phone=booking.customer_phone,
                email=booking.customer_email
            ))
            customer_id = new_customer.id
    
    if not booking.table_id:
        available_tables = get_available_tables(db, booking.date, booking.time, booking.guests)
        if not available_tables:
            return None
        booking.table_id = available_tables[0].id
    else:
        if not check_table_availability(db, booking.table_id, booking.date, booking.time):
            return None
    
    day_name = GIORNI_SETTIMANA[booking.date.weekday()]
    
    db_booking = models.Booking(
        customer_id=customer_id,
        table_id=booking.table_id,
        date=booking.date,
        time=booking.time,
        guests=booking.guests,
        day_of_week=day_name,
        status=models.BookingStatus.CONFERMATA
    )
    
    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    return db_booking