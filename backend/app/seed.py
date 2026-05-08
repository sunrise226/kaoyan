from datetime import date

from sqlalchemy.orm import Session

from .database import SessionLocal, engine, Base
from .models import ExamTimeline


def seed_timeline(db: Session):
    if db.query(ExamTimeline).count() > 0:
        return

    current_year = date.today().year
    # 考研关键时间节点（以2025年12月初试为基准）
    timelines = [
        ExamTimeline(
            title="考研预报名",
            description="应届生可在研招网进行预报名，抢占考点",
            date=date(current_year, 9, 24),
            type="报名",
        ),
        ExamTimeline(
            title="考研正式报名",
            description="所有考生在研招网完成正式报名，逾期不可补报",
            date=date(current_year, 10, 10),
            type="报名",
        ),
        ExamTimeline(
            title="网上确认",
            description="上传照片、确认报考信息，完成资格审核",
            date=date(current_year, 11, 1),
            type="确认",
        ),
        ExamTimeline(
            title="准考证打印",
            description="登录研招网下载打印准考证",
            date=date(current_year, 12, 10),
            type="考试",
        ),
        ExamTimeline(
            title="全国硕士研究生初试",
            description="第一天：政治、英语；第二天：数学、专业课",
            date=date(current_year, 12, 20),
            type="考试",
        ),
        ExamTimeline(
            title="初试成绩公布",
            description="各省教育考试院陆续公布初试成绩",
            date=date(current_year + 1, 2, 15),
            type="出分",
        ),
        ExamTimeline(
            title="国家线公布",
            description="教育部公布全国硕士研究生招生考试国家分数线",
            date=date(current_year + 1, 3, 10),
            type="出分",
        ),
        ExamTimeline(
            title="复试与调剂",
            description="各院校组织复试，考生可通过研招网申请调剂",
            date=date(current_year + 1, 3, 20),
            type="复试",
        ),
        ExamTimeline(
            title="拟录取公示",
            description="各院校公示拟录取名单",
            date=date(current_year + 1, 5, 1),
            type="录取",
        ),
    ]
    db.add_all(timelines)
    db.commit()


def init_db():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_timeline(db)
    finally:
        db.close()
