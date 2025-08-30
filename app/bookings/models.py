from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database import Base


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey(
        "users.id", ondelete="CASCADE"), nullable=False, index=True)

    place = Column(String(255), nullable=False)
    location = Column(String(255), nullable=False)
    date = Column(String(64), nullable=False)
    guests = Column(String(16), nullable=False)
    name = Column(String(255), nullable=False)
    countryCode = Column(String(16), nullable=False)
    phone = Column(String(32), nullable=False)
    email = Column(String(255), nullable=False)
    timeSlot = Column(String(64), nullable=False)
    guest = Column(Text, nullable=False)  # store JSON string of Guest[]
    specialRequests = Column(Text, nullable=True)
    paymentMethod = Column(String(64), nullable=False)
    cardNumber = Column(String(32), nullable=False)
    expiryDate = Column(String(16), nullable=False)
    billingName = Column(String(255), nullable=False)
    price = Column(String(32), nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow,
                        onupdate=datetime.utcnow, nullable=False)

    user = relationship("User", back_populates="bookings")



