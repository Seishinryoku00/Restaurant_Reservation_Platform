from sqlalchemy.orm import Session, joinedload
from datetime import datetime, date
import app.models as models
import app.schemas as schemas
import app.crud.availability as availability_crud

GIORNI_SETTIMANA = {
    0: "Lunedì", 1: "Martedì", 2: "Mercoledì", 3: "Giovedì",
    4: "Venerdì", 5: "Sabato", 6: "Domenica"
}

def get_booking(db: Session, booking_id: int):
    return db.query(models.Booking).options(
        joinedload(models.Booking.customer),
        joinedload(models.Booking.table)
    ).filter(models.Booking.id == booking_id).first()

def get_bookings(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Booking).options(
        joinedload(models.Booking.customer),
        joinedload(models.Booking.table)
    ).offset(skip).limit(limit).all()

def get_bookings_by_date(db: Session, booking_date: date):
    return db.query(models.Booking).options(
        joinedload(models.Booking.customer),
        joinedload(models.Booking.table)
    ).filter(models.Booking.date == booking_date).all()

def get_bookings_by_customer(db: Session, customer_id: int):
    return db.query(models.Booking).options(
        joinedload(models.Booking.customer),
        joinedload(models.Booking.table)
    ).filter(models.Booking.customer_id == customer_id).all()

def update_booking(db: Session, booking_id: int, booking_update: schemas.BookingUpdate):
    db_booking = get_booking(db, booking_id)
    if not db_booking:
        return None
    
    update_data = booking_update.model_dump(exclude_unset=True)
    
    if 'date' in update_data or 'time' in update_data:
        new_date = update_data.get('date', db_booking.date)
        new_time = update_data.get('time', db_booking.time)
        table_id = update_data.get('table_id', db_booking.table_id)
        
        if not availability_crud.check_table_availability(db, table_id, new_date, new_time, booking_id):
            return None
        
        if 'date' in update_data:
            update_data['day_of_week'] = GIORNI_SETTIMANA[new_date.weekday()]
    
    for key, value in update_data.items():
        setattr(db_booking, key, value)
    
    db_booking.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(db_booking)
    return db_booking

def delete_booking(db: Session, booking_id: int):
    db_booking = get_booking(db, booking_id)
    if db_booking:
        db.delete(db_booking)
        db.commit()
        return True
    return False