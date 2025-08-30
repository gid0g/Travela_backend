from pydantic import BaseModel
from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.database import get_db
from app.attractions import schemas as s
from app.attractions.models import Attraction
from app.attractions.utils import clean_image_url, clean_title, generate_travel_times


router = APIRouter(prefix="/attractions", tags=["attractions"])


def _to_out_model(entity: Attraction) -> s.AttractionOut:
    return s.AttractionOut(
        title=entity.title,
        description=entity.description,
        secondaryInfo=entity.secondary_info,
        bubbleRating_count=entity.bubble_rating_count,
        bubbleRating_rating=entity.bubble_rating,
        cardPhotos=entity.card_photos or [],
        travelTimes=entity.travel_times,
    )


@router.post("/", response_model=s.AttractionOut)
def create_attraction(payload: s.AttractionCreate, db: Session = Depends(get_db)):
    title_clean = clean_title(payload.title)
    existing = db.query(Attraction).filter(
        Attraction.title == title_clean).first()
    if existing:
        raise HTTPException(
            status_code=400, detail="Attraction with this title already exists")
    entity = Attraction(
        title=title_clean,
        description=payload.description,
        secondary_info=payload.secondaryInfo,
        bubble_rating_count=payload.bubbleRating_count,
        bubble_rating=payload.bubbleRating_rating,
        card_photos=[clean_image_url(str(url))
                     for url in (payload.cardPhotos or [])],
        travel_times=(payload.travelTimes.dict()
                      if payload.travelTimes else generate_travel_times()),
    )
    db.add(entity)
    db.commit()
    db.refresh(entity)
    return _to_out_model(entity)


@router.get("/", response_model=s.PaginatedAttractions)
def list_attractions(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    total = db.query(Attraction).count()
    offset = (page - 1) * page_size
    rows = (
        db.query(Attraction)
        .order_by(Attraction.title.asc())
        .offset(offset)
        .limit(page_size)
        .all()
    )
    items = [_to_out_model(x) for x in rows]
    total_pages = (total + page_size - 1) // page_size
    return {
        "items": items,
        "page": page,
        "page_size": page_size,
        "total": total,
        "total_pages": total_pages,
    }


@router.get("/search", response_model=s.PaginatedAttractions)
def search_attractions(
    q: str = Query(..., min_length=1,
                   description="Search query for partial title match"),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    search_term = f"%{q}%"
    total = db.query(Attraction).filter(
        Attraction.title.ilike(search_term)
    ).count()
    offset = (page - 1) * page_size
    rows = (
        db.query(Attraction)
        .filter(Attraction.title.ilike(search_term))
        .order_by(Attraction.title.asc())
        .offset(offset)
        .limit(page_size)
        .all()
    )
    items = [_to_out_model(x) for x in rows]
    total_pages = (total + page_size - 1) // page_size
    return {
        "items": items,
        "page": page,
        "page_size": page_size,
        "total": total,
        "total_pages": total_pages,
    }


@router.get("/{title}", response_model=s.AttractionOut)
def read_attraction(title: str, db: Session = Depends(get_db)):
    title_clean = clean_title(title)
    entity = db.query(Attraction).filter(
        Attraction.title == title_clean).first()
    if not entity:
        raise HTTPException(status_code=404, detail="Attraction not found")
    return _to_out_model(entity)


@router.put("/{title}", response_model=s.AttractionOut)
def update_attraction(title: str, payload: s.AttractionUpdate, db: Session = Depends(get_db)):
    title_clean = clean_title(title)
    entity = db.query(Attraction).filter(
        Attraction.title == title_clean).first()
    if not entity:
        raise HTTPException(status_code=404, detail="Attraction not found")
    if payload.description is not None:
        entity.description = payload.description
    if payload.secondaryInfo is not None:
        entity.secondary_info = payload.secondaryInfo
    if payload.bubbleRating_count is not None:
        entity.bubble_rating_count = payload.bubbleRating_count
    if payload.bubbleRating_rating is not None:
        entity.bubble_rating = payload.bubbleRating_rating
    if payload.cardPhotos is not None:
        entity.card_photos = [clean_image_url(
            str(url)) for url in payload.cardPhotos]
    if payload.travelTimes is not None:
        entity.travel_times = payload.travelTimes.dict()
    db.add(entity)
    db.commit()
    db.refresh(entity)
    return _to_out_model(entity)


class BulkDeleteRequest(BaseModel):
    titles: List[str]


@router.delete("/bulk")
def bulk_delete_attractions(payload: dict, db: Session = Depends(get_db)):
    titles = payload.get("titles", [])
    if not titles:
        raise HTTPException(status_code=400, detail="No titles provided")

    deleted = []
    not_found = []

    for t in titles:
        title_clean = clean_title(t)
        entity = db.query(Attraction).filter(
            Attraction.title == title_clean
        ).first()
        if entity:
            db.delete(entity)
            deleted.append(title_clean)
        else:
            not_found.append(title_clean)

    db.commit()
    return {"deleted": deleted, "not_found": not_found}


@router.delete("/{title}")
def delete_attraction(title: str, db: Session = Depends(get_db)):
    title_clean = clean_title(title)
    entity = db.query(Attraction).filter(
        Attraction.title == title_clean).first()
    if not entity:
        raise HTTPException(status_code=404, detail="Attraction not found")
    db.delete(entity)
    db.commit()
    return {"ok": True}


@router.post("/populate", response_model=List[s.AttractionOut])
def populate_attractions(raw_items: List[dict], db: Session = Depends(get_db)):
    results: List[s.AttractionOut] = []
    for raw in raw_items:
        title_clean = clean_title(str(raw.get("title", "")))
        if not title_clean:
            continue

        photos = []
        for photo in raw.get("cardPhotos") or []:
            try:
                if isinstance(photo, str):
                    photos.append(clean_image_url(photo))
                    continue
                url_tmpl = (photo or {}).get("sizes", {}).get("urlTemplate")
                if url_tmpl:
                    url = url_tmpl.replace(
                        "{width}", "600").replace("{height}", "400")
                    photos.append(clean_image_url(url))
            except Exception:
                continue
        bubble = raw.get("bubbleRating") or {}
        entity = db.query(Attraction).filter(
            Attraction.title == title_clean).first()
        if entity is None:
            entity = Attraction(title=title_clean)
        entity.description = raw.get("description")
        entity.secondary_info = raw.get("secondaryInfo")
        entity.bubble_rating_count = int(bubble.get(
            "count")) if bubble.get("count") else None
        entity.bubble_rating = float(bubble.get("rating")) if bubble.get(
            "rating") is not None else None
        entity.card_photos = photos
        entity.travel_times = generate_travel_times()
        db.add(entity)
        db.commit()
        db.refresh(entity)
        results.append(_to_out_model(entity))
    return results
