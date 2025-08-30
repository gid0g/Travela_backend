import json
from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.auth.routes import get_current_user
from app.auth.models import User
from app.bookings.models import Booking
from app.bookings.schemas import BookingFormData, BookingOut


router = APIRouter(prefix="/bookings", tags=["bookings"])


@router.post("/", response_model=BookingOut, status_code=status.HTTP_201_CREATED)
def create_booking(payload: BookingFormData, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    booking = Booking(
        user_id=current_user.id,
        place=payload.place,
        location=payload.location,
        date=payload.date,
        guests=payload.guests,
        name=payload.name,
        countryCode=payload.countryCode,
        phone=payload.phone,
        email=str(payload.email),
        timeSlot=payload.timeSlot,
        guest=json.dumps([g.model_dump() for g in payload.guest]),
        specialRequests=payload.specialRequests,
        paymentMethod=payload.paymentMethod,
        cardNumber=payload.cardNumber,
        expiryDate=payload.expiryDate,
        billingName=payload.billingName,
        price=payload.price,
    )
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return _to_out(booking)


@router.get("/", response_model=List[BookingOut])
def list_bookings(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    bookings = db.query(Booking).filter(
        Booking.user_id == current_user.id).order_by(Booking.created_at.desc()).all()
    return [_to_out(b) for b in bookings]


@router.put("/{booking_id}", response_model=BookingOut)
def update_booking(booking_id: int, payload: BookingFormData, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    booking = db.query(Booking).filter(
        Booking.id == booking_id, Booking.user_id == current_user.id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    for field, value in payload.model_dump().items():
        if field == "guest":
            setattr(booking, field, json.dumps(
                [g.model_dump() for g in payload.guest]))
        elif field == "email":
            setattr(booking, field, str(value))
        else:
            setattr(booking, field, value)
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return _to_out(booking)


@router.delete("/{booking_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_booking(booking_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    booking = db.query(Booking).filter(
        Booking.id == booking_id, Booking.user_id == current_user.id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    db.delete(booking)
    db.commit()
    return None


def _to_out(booking: Booking) -> BookingOut:
    data = {
        "id": booking.id,
        "place": booking.place,
        "location": booking.location,
        "date": booking.date,
        "guests": booking.guests,
        "name": booking.name,
        "countryCode": booking.countryCode,
        "phone": booking.phone,
        "email": booking.email,
        "timeSlot": booking.timeSlot,
        "guest": json.loads(booking.guest),
        "specialRequests": booking.specialRequests,
        "paymentMethod": booking.paymentMethod,
        "cardNumber": booking.cardNumber,
        "expiryDate": booking.expiryDate,
        "billingName": booking.billingName,
        "price": booking.price,
    }
    return BookingOut(**data)



