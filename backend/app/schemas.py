from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, EmailStr


# ========== User ==========
class UserRegister(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    username: str
    password: str


class UserUpdate(BaseModel):
    target_school: Optional[str] = None
    target_major: Optional[str] = None
    exam_date: Optional[date] = None
    prep_start_date: Optional[date] = None


class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    target_school: Optional[str]
    target_major: Optional[str]
    exam_date: Optional[date]
    prep_start_date: Optional[date]
    created_at: datetime

    model_config = {"from_attributes": True}


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


# ========== Subject ==========
class SubjectCreate(BaseModel):
    name: str
    target_hours: float = 0


class SubjectUpdate(BaseModel):
    name: Optional[str] = None
    target_hours: Optional[float] = None


class SubjectResponse(BaseModel):
    id: int
    user_id: int
    name: str
    target_hours: float
    created_at: datetime

    model_config = {"from_attributes": True}


# ========== StudyPlan ==========
class PlanCreate(BaseModel):
    subject_id: int
    title: str
    description: Optional[str] = None
    phase: str = "基础"  # 基础/强化/冲刺
    plan_date: date


class PlanUpdate(BaseModel):
    subject_id: Optional[int] = None
    title: Optional[str] = None
    description: Optional[str] = None
    phase: Optional[str] = None
    plan_date: Optional[date] = None


class PlanResponse(BaseModel):
    id: int
    user_id: int
    subject_id: int
    title: str
    description: Optional[str]
    phase: str
    plan_date: date
    is_completed: bool
    created_at: datetime

    model_config = {"from_attributes": True}


# ========== CheckIn ==========
class CheckInCreate(BaseModel):
    subject_id: int
    study_hours: float
    date: date
    note: Optional[str] = None


class CheckInResponse(BaseModel):
    id: int
    user_id: int
    subject_id: int
    study_hours: float
    date: date
    note: Optional[str]
    created_at: datetime

    model_config = {"from_attributes": True}


# ========== Dashboard ==========
class CountdownResponse(BaseModel):
    exam_date: Optional[date]
    days_remaining: Optional[int]
    prep_days: Optional[int]


class SubjectStats(BaseModel):
    subject_id: int
    subject_name: str
    target_hours: float
    completed_hours: float
    completion_rate: float  # 0-100


class DailyStats(BaseModel):
    date: str
    total_hours: float


class DashboardStats(BaseModel):
    subjects_stats: list[SubjectStats]
    daily_stats: list[DailyStats]
    total_study_hours: float
    total_check_ins: int


# ========== Timeline ==========
class TimelineResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    date: date
    type: str

    model_config = {"from_attributes": True}
