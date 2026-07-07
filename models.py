from sqlalchemy import Column, String, Integer
from database import Base

class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    phone = Column(String, unique= True)
    doctor = Column(String, nullable = False)
    appointment_date = Column(String, nullable=False)
    status = Column(String, default="scheduled")