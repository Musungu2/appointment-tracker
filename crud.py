# database operations
from sqlalchemy.orm import Session
import models, schema

# CREATE
def create_appointment(db:Session, appointment: schema.AppointmentCreate):
    db_appointment = models.Appointment(**appointment.model_dump())
    db.add(db_appointment)
    db.commit()
    db.refresh(db_appointment)

    return db_appointment

# read one record
def get_appointment(db:Session, appointment_id: int):
    return db.query(models.Appointment).filter(models.Appointment.id == appointment_id).first()

# read all records
def get_appointments(db:Session):
    return db.query(models.Appointment).all()

# Update a record
def  update_appointment(db:Session, appointment_id: int, data: schema.AppointmentUpdate):
    appointment = db.query(models.Appointment).filter(models.Appointment.id == appointment_id).first()
    if not appointment:
        return None
    updates = data.model_dump(exclude_unset=True)
    for field, value in updates.items():
        setattr(appointment, field, value)

    db.commit()
    db.refresh(appointment)
    return appointment

# DELETE a record
def delete_appointment(db: Session, appointment_id: int):
    appointment = db.query(models.Appointment).filter(models.Appointment.id == appointment_id).first()
    if not appointment:
        return None
   
    db.delete(appointment)
 
    return appointment