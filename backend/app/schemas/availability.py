from pydantic import BaseModel
from datetime import date, time

class AvailabilityCheck(BaseModel):
    date: date
    time: time
    guests: int

class AvailableTable(BaseModel):
    id: int
    number: int
    capacity: int