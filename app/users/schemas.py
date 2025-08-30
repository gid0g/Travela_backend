from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class UserUpdate(BaseModel):
    full_name: Optional[str] = Field(default=None, min_length=2)
    email: Optional[EmailStr] = None
    password: Optional[str] = Field(default=None, min_length=6)


class UserProfile(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    profile_image_url: Optional[str] = None
    booking_count: int = 0
    favorite_count: int = 0

    class Config:
        from_attributes = True
