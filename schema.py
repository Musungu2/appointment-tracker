from pydantic import BaseModel
from typing import Optional

class AppointmentCreate(BaseModel):
    name: str
    phone: str
    doctor: str
    appointment_date: str
    status: str = "scheduled"


class AppointmentUpdate(BaseModel):
    name: Optional[str] = None # name is optional, of not sent, it is None (skip updating)
    phone: Optional[str] = None
    doctor: Optional[str] = None
    appointment_date: Optional[str] = None
    status: Optional[str] = None


class AppointmentResponse(BaseModel):
    id: int
    name: str
    phone: str
    doctor: str
    appointment_date: str
    status: str

    
    class Config: 
        from_attributes = True 