from sqlalchemy.orm import Session
import models, schemas
from datetime import datetime

# ----------- Courses -----------
def create_course(db: Session, course: schemas.CourseCreate):
    new_course = models.Course(
        code=course.code,
        name=course.name,
        category=course.category,
        instructor=course.instructor,
        keywords=course.keywords
    )
    db.add(new_course)
    db.commit()
    db.refresh(new_course)
    return new_course


def get_all_courses(db: Session):  # ✅ this matches routes.py
    return db.query(models.Course).all()

    return db.query(models.Course).all()

def search_courses(db: Session, keyword: str):
    keyword = keyword.lower()
    return db.query(models.Course).filter(models.Course.keywords.ilike(f"%{keyword}%")).all()

# ----------- Sessions -----------
def create_session(db: Session, session: schemas.SessionCreate):
    db_session = models.Session(**session.dict())
    db.add(db_session)
    db.commit()
    db.refresh(db_session)
    return db_session

from models import Session as SessionModel 

def get_all_sessions(db):
    """Retrieve all sessions from the database."""
    return db.query(SessionModel).order_by(SessionModel.id).all()


# ----------- Enrollments -----------
def enroll_student(db: Session, enrollment: schemas.EnrollmentCreate):
    db_enroll = models.Enrollment(**enrollment.dict(), enrolled_at=datetime.utcnow())
    db.add(db_enroll)
    db.commit()
    db.refresh(db_enroll)
    return db_enroll

def get_enrollments(db: Session):
    return db.query(models.Enrollment).all()

# ----------- Chat Messages -----------
def save_chat_message(db: Session, session_id: str, message: str, bot_response: str, intent: str):
    db_msg = models.ChatMessage(session_id=session_id, message=message, bot_response=bot_response, intent=intent)
    db.add(db_msg)
    db.commit()
    db.refresh(db_msg)
    return db_msg

from sqlalchemy.orm import Session as DBSession
from models import Session, ChatMessage

def get_sessions_by_email(db: DBSession, email: str):
    """Get all chat sessions for a specific user by email."""
    return db.query(Session).filter(Session.user_email == email).all()

def get_chat_history(db: DBSession, email: str):
    sessions = get_sessions_by_email(db, email)
    history = []
    for s in sessions:
        messages = db.query(ChatMessage).filter(ChatMessage.session_id == s.session_id).all()
        history.append({
            "session_id": s.session_id,
            "user_email": s.user_email,
            "started_at": s.started_at,
            "messages": [
                {"message": m.message, "timestamp": m.timestamp}
                for m in messages
            ]
        })
    return history



