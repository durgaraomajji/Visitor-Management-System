from datetime import date
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import and_

from app.models.visit import Visit
from app.models.visitor import Visitor
from app.schemas.visit import VisitCreate, VisitUpdate


def create_visit(visit: VisitCreate, db: Session):

    visitor = (
        db.query(Visitor)
        .filter(Visitor.id == visit.visitor_id)
        .first()
    )

    if not visitor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Visitor not found"
        )

    # Prevent duplicate active visit
    active_visit = (
        db.query(Visit)
        .filter(
            and_(
                Visit.visitor_id == visit.visitor_id,
                Visit.status.in_(["Scheduled", "Checked In"])
            )
        )
        .first()
    )

    if active_visit:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Visitor already has an active visit"
        )

    # Check check-in/check-out time
    if visit.check_in and visit.check_out:
        if visit.check_out <= visit.check_in:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Check-out time must be greater than check-in time"
            )

    new_visit = Visit(
        visitor_id=visit.visitor_id,
        host_name=visit.host_name,
        department=visit.department,
        visit_date=visit.visit_date,
        check_in=visit.check_in,
        check_out=visit.check_out,
        status=visit.status
    )

    db.add(new_visit)
    db.commit()
    db.refresh(new_visit)

    return new_visit


def get_all_visits(
    db: Session,
    page: int = 1,
    limit: int = 10
):

    offset = (page - 1) * limit

    visits = (
        db.query(Visit)
        .offset(offset)
        .limit(limit)
        .all()
    )

    return visits


def get_visit(
    visit_id: int,
    db: Session
):

    visit = (
        db.query(Visit)
        .filter(Visit.id == visit_id)
        .first()
    )

    if not visit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Visit not found"
        )

    return visit
def update_visit(
    visit_id: int,
    visit_data: VisitUpdate,
    db: Session
):

    visit = (
        db.query(Visit)
        .filter(Visit.id == visit_id)
        .first()
    )

    if not visit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Visit not found"
        )

    update_data = visit_data.model_dump(exclude_unset=True)

    # Cannot check out before checking in
    check_in = update_data.get("check_in", visit.check_in)
    check_out = update_data.get("check_out", visit.check_out)

    if check_out and not check_in:
        raise HTTPException(
            status_code=400,
            detail="Cannot check out before checking in"
        )

    # Check-out must be greater than check-in
    if check_in and check_out:
        if check_out <= check_in:
            raise HTTPException(
                status_code=400,
                detail="Check-out time must be greater than check-in time"
            )

    for key, value in update_data.items():
        setattr(visit, key, value)

    db.commit()
    db.refresh(visit)

    return visit


def filter_visits(
    db: Session,
    visit_date=None,
    status=None,
    page: int = 1,
    limit: int = 10
):

    query = db.query(Visit)

    if visit_date:
        query = query.filter(
            Visit.visit_date == visit_date
        )

    if status:
        query = query.filter(
            Visit.status == status
        )

    offset = (page - 1) * limit

    return (
        query
        .offset(offset)
        .limit(limit)
        .all()
    )


def todays_visitors(db: Session):

    today = date.today()

    visits = (
        db.query(Visit)
        .filter(Visit.visit_date == today)
        .all()
    )

    return visits