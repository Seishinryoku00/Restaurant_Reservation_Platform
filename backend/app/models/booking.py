from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Enum, Date, Time
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime
from app.models.booking_status import BookingStatus

class Booking(Base):
    __tablename__ = "bookings"
    
    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    table_id = Column(Integer, ForeignKey("tables.id"), nullable=False)
    date = Column(Date, nullable=False)
    day_of_week = Column(String(20), nullable=False)
    time = Column(Time, nullable=False)
    guests = Column(Integer, nullable=False)
    status = Column(Enum(BookingStatus), default=BookingStatus.IN_ATTESA)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    customer = relationship("Customer", back_populates="bookings")
    table = relationship("Table", back_populates="bookings")