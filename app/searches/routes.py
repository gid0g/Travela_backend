from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.auth.routes import get_current_user
from app.auth.models import User
from app.searches.models import Search
from app.searches.schemas import SearchCreate, SearchOut


router = APIRouter(prefix="/searches", tags=["searches"])


@router.post("/", response_model=SearchOut, status_code=status.HTTP_201_CREATED)
def add_search(payload: SearchCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    search = Search(user_id=current_user.id, name=payload.name,
                    location=payload.location)
    db.add(search)
    db.commit()
    db.refresh(search)
    return {"id": search.id, "name": search.name, "location": search.location}


@router.get("/", response_model=List[SearchOut])
def list_searches(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    searches = db.query(Search).filter(
        Search.user_id == current_user.id).order_by(Search.created_at.desc()).all()
    return [{"id": s.id, "name": s.name, "location": s.location} for s in searches]


@router.delete("/clear", status_code=status.HTTP_204_NO_CONTENT)
def clear_searches(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db.query(Search).filter(Search.user_id == current_user.id).delete()
    db.commit()
    return None



