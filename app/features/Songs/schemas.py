from pydantic import BaseModel, Field


class SongCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    genre: str | None = None
    length: int = Field(ge=0)


class SongRead(BaseModel):
    id: int
    name: str
    genre: str
    length: int

    class Config:
        from_attributes = True
