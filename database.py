from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker
 
# database url(tells SQLAlchemy where our database lives)
DATABASE_URL = "sqlite:///./appointments.db" 

# create engine(actual connection to the database)
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# create session
SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

# a parent class for all our database models
# class Appointment(Base) will know Appointment is database table
Base = declarative_base()


def get_db():
    db = SessionLocal() # creates a fresh database session, store in db variable
    try:
        yield db # give session to whoever called get_db and PAUSE
    finally: # this block runs no matter what
        db.close() # close the session