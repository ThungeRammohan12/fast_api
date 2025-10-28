from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
import schemas, services
from chatbot import ChatBot

router = APIRouter(prefix="/api")

# DB dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

chatbot = ChatBot(services)

# ---------- API Routes ----------

@router.get("/")
def welcome():
    return {"message": "Welcome to AI Campus Chatbot API"}

@router.post("/chat")
def chat_with_bot(session_id: str, message: str, db: Session = Depends(get_db)):
    intent, response = chatbot.process_message(db, session_id, message)
    services.save_chat_message(db, session_id, message, response, intent)
    return {"session_id": session_id, "intent": intent, "response": response}

@router.post("/enroll")
def enroll_student(enroll: schemas.EnrollmentCreate, db: Session = Depends(get_db)):
    return services.enroll_student(db, enroll)

@router.post("/api/courses", response_model=schemas.CourseResponse)
def add_course(course: schemas.CourseCreate, db: Session = Depends(get_db)):
    return services.create_course(db, course)

@router.get("/api/courses", response_model=list[schemas.CourseResponse])
def list_courses(db: Session = Depends(get_db)):
    return services.get_all_courses(db)


@router.get("/courses/search")
def search_courses(keyword: str, db: Session = Depends(get_db)):
    return services.search_courses(db, keyword)

@router.get("/enrollments")
def get_all_enrollments(db: Session = Depends(get_db)):
    return services.get_enrollments(db)

@router.post("/session")
def create_session(session: schemas.SessionCreate, db: Session = Depends(get_db)):
    return services.create_session(db, session)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/sessions")
def get_all_sessions(db: Session = Depends(get_db)):
    """Fetch all records from the sessions table."""
    sessions = services.get_all_sessions(db)
    return [
        {
            "id": s.id,
            "session_id": s.session_id,
            "user_email": s.user_email,
            "started_at": s.started_at
        }
        for s in sessions
    ]

@router.get("/chat-history")
def chat_history(email: str, db: Session = Depends(get_db)):
    return services.get_chat_history(db, email)
