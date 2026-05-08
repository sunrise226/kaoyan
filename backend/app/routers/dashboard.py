from datetime import date, datetime

from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import User, Subject, CheckIn, ExamTimeline
from ..schemas import (
    CountdownResponse, SubjectStats, DailyStats, DashboardStats, TimelineResponse
)
from ..auth import get_current_user

router = APIRouter(prefix="/api/dashboard", tags=["仪表盘"])


@router.get("/countdown", response_model=CountdownResponse)
def get_countdown(current_user: User = Depends(get_current_user)):
    exam_date = current_user.exam_date
    prep_start = current_user.prep_start_date
    today = date.today()

    days_remaining = (exam_date - today).days if exam_date else None
    prep_days = (today - prep_start).days if prep_start else None

    return CountdownResponse(
        exam_date=exam_date,
        days_remaining=days_remaining,
        prep_days=prep_days,
    )


@router.get("/stats", response_model=DashboardStats)
def get_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    # 各科学习统计
    subjects = db.query(Subject).filter(Subject.user_id == current_user.id).all()
    subjects_stats: list[SubjectStats] = []
    total_hours = 0.0
    total_checkins = 0

    for subject in subjects:
        completed = db.query(func.coalesce(func.sum(CheckIn.study_hours), 0)).filter(
            CheckIn.subject_id == subject.id
        ).scalar()
        total_hours += completed
        rate = (completed / subject.target_hours * 100) if subject.target_hours > 0 else 0
        subjects_stats.append(SubjectStats(
            subject_id=subject.id,
            subject_name=subject.name,
            target_hours=subject.target_hours,
            completed_hours=float(completed),
            completion_rate=round(min(rate, 100), 1),
        ))

    # 每日学习统计（近30天）
    daily_raw = db.query(
        CheckIn.date, func.sum(CheckIn.study_hours)
    ).filter(
        CheckIn.user_id == current_user.id
    ).group_by(CheckIn.date).order_by(CheckIn.date.asc()).limit(30).all()

    daily_stats = [
        DailyStats(date=str(d), total_hours=round(float(h), 1))
        for d, h in daily_raw
    ]

    total_checkins = db.query(func.count(CheckIn.id)).filter(
        CheckIn.user_id == current_user.id
    ).scalar() or 0

    return DashboardStats(
        subjects_stats=subjects_stats,
        daily_stats=daily_stats,
        total_study_hours=round(total_hours, 1),
        total_check_ins=total_checkins,
    )


@router.get("/timeline", response_model=list[TimelineResponse])
def get_timeline(db: Session = Depends(get_db)):
    today = date.today()
    return db.query(ExamTimeline).filter(
        ExamTimeline.date >= today
    ).order_by(ExamTimeline.date.asc()).all()
