from typing import Optional

from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from sqlalchemy.orm import Session

from app.auth.routes import get_current_user
from app.auth.models import User
from app.users.schemas import UserUpdate, UserProfile
from app.database import get_db
from app.core.config import settings
from app.core.security import hash_password
import os
import shutil


router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserProfile)
def read_me(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile_url: Optional[str] = None
    if current_user.profile_image_path:
        # Expose as static path; actual static mounting will happen in main.py
        profile_url = f"/media/profiles/{os.path.basename(current_user.profile_image_path)}"

    # Count bookings and favorites
    from app.bookings.models import Booking
    from app.favorites.models import Favorite

    booking_count = db.query(Booking).filter(
        Booking.user_id == current_user.id).count()
    favorite_count = db.query(Favorite).filter(
        Favorite.user_id == current_user.id).count()

    return {
        "id": current_user.id,
        "full_name": current_user.full_name,
        "email": current_user.email,
        "profile_image_url": profile_url,
        "booking_count": booking_count,
        "favorite_count": favorite_count,
    }


@router.put("/me/update", response_model=UserProfile)
def update_me(
    payload: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if payload.full_name is not None:
        current_user.full_name = payload.full_name
    if payload.email is not None:
        # naive uniqueness check
        existing = db.query(User).filter(
            User.email == payload.email, User.id != current_user.id).first()
        if existing:
            raise HTTPException(status_code=400, detail="Email already in use")
        current_user.email = payload.email
    if payload.password is not None:
        current_user.hashed_password = hash_password(payload.password)
    db.add(current_user)
    db.commit()
    db.refresh(current_user)

    profile_url: Optional[str] = None
    if current_user.profile_image_path:
        profile_url = f"/media/profiles/{os.path.basename(current_user.profile_image_path)}"

    # Count bookings and favorites
    from app.bookings.models import Booking
    from app.favorites.models import Favorite

    booking_count = db.query(Booking).filter(
        Booking.user_id == current_user.id).count()
    favorite_count = db.query(Favorite).filter(
        Favorite.user_id == current_user.id).count()

    return {
        "id": current_user.id,
        "full_name": current_user.full_name,
        "email": current_user.email,
        "profile_image_url": profile_url,
        "booking_count": booking_count,
        "favorite_count": favorite_count,
    }


@router.post("/me/upload-profile-image", response_model=UserProfile)
def upload_profile_image(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    filename = f"user_{current_user.id}_{file.filename}"
    dest_path = os.path.join(settings.profile_upload_dir, filename)
    with open(dest_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    current_user.profile_image_path = dest_path
    db.add(current_user)
    db.commit()
    db.refresh(current_user)
    profile_url = f"/media/profiles/{filename}"

    # Count bookings and favorites
    from app.bookings.models import Booking
    from app.favorites.models import Favorite

    booking_count = db.query(Booking).filter(
        Booking.user_id == current_user.id).count()
    favorite_count = db.query(Favorite).filter(
        Favorite.user_id == current_user.id).count()

    return {
        "id": current_user.id,
        "full_name": current_user.full_name,
        "email": current_user.email,
        "profile_image_url": profile_url,
        "booking_count": booking_count,
        "favorite_count": favorite_count,
    }
