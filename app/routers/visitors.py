from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import receptionist_required
from app.models.user import User
from app.schemas.visitor import VisitorCreate, VisitorUpdate
from app.services.visitor_service import (
    create_visitor,
    get_all_visitors,
    get_visitor,
    update_visitor,
    delete_visitor,
    search_visitors
)

router = APIRouter(
    prefix="/visitors",
    tags=["Visitors"]
)


@router.post("/")
def add_visitor(
    visitor: VisitorCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(receptionist_required)
):
    return create_visitor(visitor, db)


@router.get("/")
def list_visitors(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1),
    db: Session = Depends(get_db),
    current_user: User = Depends(receptionist_required)
):
    return get_all_visitors(db, page, limit)


@router.get("/{visitor_id}")
def get_single_visitor(
    visitor_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(receptionist_required)
):
    return get_visitor(visitor_id, db)


@router.put("/{visitor_id}")
def edit_visitor(
    visitor_id: int,
    visitor: VisitorUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(receptionist_required)
):
    return update_visitor(visitor_id, visitor, db)


@router.delete("/{visitor_id}")
def remove_visitor(
    visitor_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(receptionist_required)
):
    return delete_visitor(visitor_id, db)


@router.get("/search/")
def search(
    keyword: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(receptionist_required)
):
    return search_visitors(keyword, db)