from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.core.errors import NotFoundError, ConflictError, ValidationError
from .schemas import SongCreate, SongRead
from .repository import SongRepository
from .services import SongService

router = APIRouter(prefix="/songs", tags=["song"])


def get_service(db: Session = Depends(get_db)) -> SongService:
    return SongService(SongRepository(db))


@router.post("/", response_model=SongRead, status_code=201)
def create_song(payload: SongCreate, svc: SongService = Depends(get_service)):
    try:
        return svc.create_song(payload)
    except ConflictError as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.get("/{song_id}", response_model=SongRead)
def get_song(song_id: int, svc: SongService = Depends(get_service)):
    try:
        return svc.get_song(song_id)
    except NotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/", response_model=list[SongRead])
def list_songs(
    q: str | None = None,
    limit: int = 20,
    offset: int = 0,
    svc: SongService = Depends(get_service),
):
    return svc.list_songs(q=q, limit=limit, offset=offset)


@router.put("/{song_id}", response_model=SongRead)
def update_song(
    song_id: int, payload: SongCreate, svc: SongService = Depends(get_service)
):
    try:
        return svc.update_song(song_id, payload)
    except NotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ConflictError as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.delete("/{song_id}", status_code=204)
def delete_song(song_id: int, svc: SongService = Depends(get_service)):
    try:
        svc.delete_song(song_id)
    except NotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
