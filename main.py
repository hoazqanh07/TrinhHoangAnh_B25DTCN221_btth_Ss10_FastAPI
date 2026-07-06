from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from schema import ShipmentCreate
import use_service

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/shipments", status_code=status.HTTP_201_CREATED)
def create_shipment(
    shipment: ShipmentCreate,
    db: Session = Depends(get_db)):
    return use_service.create_shipment(db, shipment)

@app.get("/shipments")
def get_all_shipments(db: Session = Depends(get_db)):
    return use_service.get_all_shipments(db)