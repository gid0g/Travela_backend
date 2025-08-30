from typing import List, Optional
from pydantic import BaseModel, EmailStr


class Guest(BaseModel):
    id: str
    name: str
    age: str
    dietaryRestrictions: str


class BookingFormData(BaseModel):
    place: str
    location: str
    date: str
    guests: str
    name: str
    countryCode: str
    phone: str
    email: EmailStr
    timeSlot: str
    guest: List[Guest]
    specialRequests: Optional[str] = None
    paymentMethod: str
    cardNumber: str
    expiryDate: str
    billingName: str
    price: str


class BookingOut(BookingFormData):
    id: int

    class Config:
        from_attributes = True



