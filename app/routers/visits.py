from datetime import date
from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import receptionist_required
from app.models.user import User
from app.schemas.visit import VisitCreate, VisitUpdate
from app.services.visit_service import (
    create_visit,
    get_all_visits,
    get_visit,
    update_visit,
    filter_visits,
    todays_visitors
)

router = APIRouter(
    prefix="/visits",
    tags=["Visits"]
)


@router.post("/")
def add_visit(
    visit: VisitCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(receptionist_required)
):
    return create_visit(visit, db)


@router.get("/")
def list_visits(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1),
    db: Session = Depends(get_db),
    current_user: User = Depends(receptionist_required)
):
    return get_all_visits(
        db=db,
        page=page,
        limit=limit
    )


@router.get("/{visit_id}")
def get_single_visit(
    visit_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(receptionist_required)
):
    return get_visit(visit_id, db)


@router.put("/{visit_id}")
def edit_visit(
    visit_id: int,
    visit: VisitUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(receptionist_required)
):
    return update_visit(
        visit_id,
        visit,
        db
    )


@router.get("/filter/")
def filter_visit_records(
    visit_date: Optional[date] = None,
    status: Optional[str] = None,
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1),
    db: Session = Depends(get_db),
    current_user: User = Depends(receptionist_required)
):
    return filter_visits(
        db=db,
        visit_date=visit_date,
        status=status,
        page=page,
        limit=limit
    )


@router.get("/today/")
def today_visits(
    db: Session = Depends(get_db),
    current_user: User = Depends(receptionist_required)
):
    return todays_visitors(db)