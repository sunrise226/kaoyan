from datetime import date
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import User, Subject, StudyPlan
from ..schemas import PlanCreate, PlanUpdate, PlanResponse
from ..auth import get_current_user

router = APIRouter(prefix="/api/plans", tags=["计划"])


@router.get("/", response_model=list[PlanResponse])
def list_plans(
    plan_date: Optional[date] = Query(None),
    phase: Optional[str] = Query(None),
    subject_id: Optional[int] = Query(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    q = db.query(StudyPlan).filter(StudyPlan.user_id == current_user.id)
    if plan_date:
        q = q.filter(StudyPlan.plan_date == plan_date)
    if phase:
        q = q.filter(StudyPlan.phase == phase)
    if subject_id:
        q = q.filter(StudyPlan.subject_id == subject_id)
    return q.order_by(StudyPlan.plan_date.desc()).all()


@router.post("/", response_model=PlanResponse, status_code=201)
def create_plan(
    data: PlanCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    subject = db.query(Subject).filter(
        Subject.id == data.subject_id, Subject.user_id == current_user.id
    ).first()
    if not subject:
        raise HTTPException(status_code=404, detail="科目不存在")
    plan = StudyPlan(
        user_id=current_user.id,
        subject_id=data.subject_id,
        title=data.title,
        description=data.description,
        phase=data.phase,
        plan_date=data.plan_date,
    )
    db.add(plan)
    db.commit()
    db.refresh(plan)
    return plan


@router.put("/{plan_id}", response_model=PlanResponse)
def update_plan(
    plan_id: int,
    data: PlanUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    plan = db.query(StudyPlan).filter(
        StudyPlan.id == plan_id, StudyPlan.user_id == current_user.id
    ).first()
    if not plan:
        raise HTTPException(status_code=404, detail="计划不存在")
    if data.subject_id is not None:
        plan.subject_id = data.subject_id
    if data.title is not None:
        plan.title = data.title
    if data.description is not None:
        plan.description = data.description
    if data.phase is not None:
        plan.phase = data.phase
    if data.plan_date is not None:
        plan.plan_date = data.plan_date
    db.commit()
    db.refresh(plan)
    return plan


@router.patch("/{plan_id}/complete", response_model=PlanResponse)
def toggle_complete(
    plan_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    plan = db.query(StudyPlan).filter(
        StudyPlan.id == plan_id, StudyPlan.user_id == current_user.id
    ).first()
    if not plan:
        raise HTTPException(status_code=404, detail="计划不存在")
    plan.is_completed = not plan.is_completed
    db.commit()
    db.refresh(plan)
    return plan


@router.delete("/{plan_id}", status_code=204)
def delete_plan(
    plan_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    plan = db.query(StudyPlan).filter(
        StudyPlan.id == plan_id, StudyPlan.user_id == current_user.id
    ).first()
    if not plan:
        raise HTTPException(status_code=404, detail="计划不存在")
    db.delete(plan)
    db.commit()
