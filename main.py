from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models, schema, crud
from database import get_db, engine

models.Base.metadata.create_all(bind=engine)


app = FastAPI(title ="Patient Appointment API", description="Tracks patients appointment with FastAPI")

# ROUTES

@app.post("/appointments", response_model= schema.AppointmentResponse)
def create_appointment(appointment: schema.AppointmentCreate, db: Session = Depends(get_db)):
    return crud.create_appointment(appointment, db)

@app.get("/appointments", response_model= List[schema.AppointmentResponse])
def get_appointments(db: Session = Depends(get_db)):
    return crud.get_appointments(db)

# get one appointment
@app.get("/appointments/{appointment_id}", response_model = schema.AppointmentResponse)
def get_appointment(appointment_id: int, db:Session = Depends(get_db)):
    appointment = crud.get_appointment(db, appointment_id)
    if not appointment:
        raise HTTPException(404, "record not found")
    return appointment


# update
@app.put("/appoitments/{appoitment_id}", response_model = schema.AppointmentUpdate)
def update_appointment(appointment_id: int, data: schema.AppointmentUpdate, db: Session = Depends(get_db)):
    updated_appointment = crud.update_appointment(db, appointment_id, data)

    if not updated_appointment:
        raise HTTPException(404, "record already recorded")
    
    return updated_appointment


# delete
@app.delete("/appointments/{appointment_id}")
def delete_appointment(appointment_id: int, db: Session = Depends(get_db)):
    appointment = crud.delete_appointment(db, appointment_id)
    if not appointment:
        raise HTTPException(404, "record not found")
    return {"Message": "record deleted succesfully"}
