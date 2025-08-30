from pydantic import BaseModel


class SearchResult(BaseModel):
    id: str
    name: str
    location: str


class SearchCreate(BaseModel):
    name: str
    location: str


class SearchOut(SearchCreate):
    id: int

    class Config:
        from_attributes = True



