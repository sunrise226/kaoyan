from datetime import date
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import User, Subject, CheckIn
from ..schemas import CheckInCreate, CheckInResponse
from ..auth import get_current_user

router = APIRouter(prefix="/api/checkins", tags=["打卡"])


@router.get("/", response_model=list[CheckInResponse])
def list_checkins(
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    subject_id: Optional[int] = Query(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    q = db.query(CheckIn).filter(CheckIn.user_id == current_user.id)
    if start_date:
        q = q.filter(CheckIn.date >= start_date)
    if end_date:
        q = q.filter(CheckIn.date <= end_date)
    if subject_id:
        q = q.filter(CheckIn.subject_id == subject_id)
    return q.order_by(CheckIn.date.desc()).all()


@router.post("/", response_model=CheckInResponse, status_code=201)
def create_checkin(
    data: CheckInCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    subject = db.query(Subject).filter(
        Subject.id == data.subject_id, Subject.user_id == current_user.id
    ).first()
    if not subject:
        raise HTTPException(status_code=404, detail="科目不存在")
    checkin = CheckIn(
        user_id=current_user.id,
        subject_id=data.subject_id,
        study_hours=data.study_hours,
        date=data.date,
        note=data.note,
    )
    db.add(checkin)
    db.commit()
    db.refresh(checkin)
    return checkin


@router.delete("/{checkin_id}", status_code=204)
def delete_checkin(
    checkin_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    checkin = db.query(CheckIn).filter(
        CheckIn.id == checkin_id, CheckIn.user_id == current_user.id
    ).first()
    if not checkin:
        raise HTTPException(status_code=404, detail="打卡记录不存在")
    db.delete(checkin)
    db.commit()
