from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas
from database import engine, SessionLocal
from sqlalchemy.orm import joinedload


models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close() 



@app.post("/api/v1/parents/")
def create_parents(name:str, email:str, db: Session = Depends(get_db)):
    new_parents = models.Parent(name=name, email=email)
    db.add(new_parents)
    db.commit()
    db.refresh(new_parents)
    return new_parents

@app.post("/api/v1/lsas/")
def create_lsa(name:str, skills:str, db:Session = Depends(get_db)):
    new_lsa = models.LSA_Profile(name=name, skills=skills)
    db.add(new_lsa)
    db.commit()
    db.refresh(new_lsa)
    return new_lsa

@app.get("/api/v1/lsas/search/")
def search_lsas(skill:str, db:Session = Depends(get_db)):
    return db.query(models.LSA_Profile).filter(
models.LSA_Profile.skills.contains(skill),
(models.LSA_Profile.available == True)
).all()


@app.get("/api/v1/bookings/")
def get_bookings(db:Session = Depends(get_db)):
    bookings = db.query(models.Booking_Request).options(
        joinedload(models.Booking_Request.parent),
        joinedload(models.Booking_Request.lsa)
    ).all()

    return[{"id":b.id, "parent": b.parent.name, "lsa": b.lsa.name} for b in bookings]

@app.post("/api/v1/bookings/")
def create_booking(booking: schemas.BookingCreate, db:Session = Depends(get_db)):
    existing = db.query(models.Booking_Request).filter(
        models.Booking_Request.lsa_id == booking.lsa_id,\
        models.Booking_Request.status =="pending" 
    ).first()

    if existing:
        raise HTTPException(status_code=404, detail="This LSA is already booked")

    new_booking = models.Booking_Request(parent_id=booking.parent_id, lsa_id=booking.lsa_id)
    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)
    return new_booking


       