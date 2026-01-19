from pydantic import BaseModel, EmailStr
from datetime import date, time, datetime
from typing import Optional
from app.models.booking_status import BookingStatus
from app.schemas.customer import Customer
from app.schemas.table import Table

class BookingBase(BaseModel):
    date: date
    time: time
    guests: int

class BookingCreate(BookingBase):
    customer_id: Optional[int] = None
    customer_name: Optional[str] = None
    customer_phone: Optional[str] = None
    customer_email: Optional[EmailStr] = None
    table_id: Optional[int] = None

class BookingUpdate(BaseModel):
    date: Optional[date] = None # type: ignore
    time: Optional[time] = None # type: ignore
    guests: Optional[int] = None
    table_id: Optional[int] = None
    status: Optional[BookingStatus] = None

class Booking(BookingBase):
    id: int
    customer_id: int
    table_id: int
    day_of_week: str
    status: BookingStatus
    created_at: datetime
    updated_at: datetime
    customer: Customer
    table: Table
    
    class Config:
        from_attributes = True
