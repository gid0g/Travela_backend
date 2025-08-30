from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.auth.routes import get_current_user
from app.auth.models import User
from app.favorites.models import Favorite
from app.favorites.schemas import FavoriteCreate, FavoriteOut


router = APIRouter(prefix="/favorites", tags=["favorites"])


@router.post("/", response_model=FavoriteOut, status_code=status.HTTP_201_CREATED)
def add_favorite(payload: FavoriteCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    favorite = Favorite(user_id=current_user.id,
                        hotel=payload.hotel.model_dump())
    db.add(favorite)
    db.commit()
    db.refresh(favorite)
    return {"id": favorite.id, "hotel": favorite.hotel}


@router.get("/", response_model=List[FavoriteOut])
def list_favorites(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    favorites = db.query(Favorite).filter(
        Favorite.user_id == current_user.id).order_by(Favorite.created_at.desc()).all()
    return [{"id": f.id, "hotel": f.hotel} for f in favorites]


@router.delete("/{favorite_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_favorite(favorite_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    favorite = db.query(Favorite).filter(
        Favorite.id == favorite_id, Favorite.user_id == current_user.id).first()
    if not favorite:
        raise HTTPException(status_code=404, detail="Favorite not found")
    db.delete(favorite)
    db.commit()
    return None



