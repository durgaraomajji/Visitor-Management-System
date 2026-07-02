from sqlalchemy.orm import Session
from sqlalchemy import or_
from fastapi import HTTPException, status

from app.models.visitor import Visitor
from app.schemas.visitor import VisitorCreate, VisitorUpdate


def create_visitor(visitor: VisitorCreate, db: Session):

    existing_email = (
        db.query(Visitor)
        .filter(Visitor.email == visitor.email)
        .first()
    )

    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already exists"
        )

    existing_phone = (
        db.query(Visitor)
        .filter(Visitor.phone == visitor.phone)
        .first()
    )

    if existing_phone:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Phone number already exists"
        )

    new_visitor = Visitor(
        name=visitor.name,
        phone=visitor.phone,
        email=visitor.email,
        company=visitor.company,
        purpose_of_visit=visitor.purpose_of_visit
    )

    db.add(new_visitor)
    db.commit()
    db.refresh(new_visitor)

    return new_visitor


def get_all_visitors(
    db: Session,
    page: int = 1,
    limit: int = 10
):
    offset = (page - 1) * limit

    visitors = (
        db.query(Visitor)
        .offset(offset)
        .limit(limit)
        .all()
    )

    return visitors


def get_visitor(
    visitor_id: int,
    db: Session
):

    visitor = (
        db.query(Visitor)
        .filter(Visitor.id == visitor_id)
        .first()
    )

    if not visitor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Visitor not found"
        )

    return visitor


def update_visitor(
    visitor_id: int,
    visitor_data: VisitorUpdate,
    db: Session
):

    visitor = (
        db.query(Visitor)
        .filter(Visitor.id == visitor_id)
        .first()
    )

    if not visitor:
        raise HTTPException(
            status_code=404,
            detail="Visitor not found"
        )

    if visitor_data.email:

        existing_email = (
            db.query(Visitor)
            .filter(
                Visitor.email == visitor_data.email,
                Visitor.id != visitor_id
            )
            .first()
        )

        if existing_email:
            raise HTTPException(
                status_code=400,
                detail="Email already exists"
            )

    if visitor_data.phone:

        existing_phone = (
            db.query(Visitor)
            .filter(
                Visitor.phone == visitor_data.phone,
                Visitor.id != visitor_id
            )
            .first()
        )

        if existing_phone:
            raise HTTPException(
                status_code=400,
                detail="Phone number already exists"
            )

    update_data = visitor_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(visitor, key, value)

    db.commit()
    db.refresh(visitor)

    return visitor


def delete_visitor(
    visitor_id: int,
    db: Session
):

    visitor = (
        db.query(Visitor)
        .filter(Visitor.id == visitor_id)
        .first()
    )

    if not visitor:
        raise HTTPException(
            status_code=404,
            detail="Visitor not found"
        )

    db.delete(visitor)
    db.commit()

    return {
        "message": "Visitor deleted successfully"
    }


def search_visitors(
    keyword: str,
    db: Session
):

    visitors = (
        db.query(Visitor)
        .filter(
            or_(
                Visitor.name.ilike(f"%{keyword}%"),
                Visitor.phone.ilike(f"%{keyword}%")
            )
        )
        .all()
    )

    return visitors