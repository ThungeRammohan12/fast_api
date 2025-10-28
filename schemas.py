from pydantic import BaseModel
from datetime import datetime


# ---------------- Courses ----------------
class CourseBase(BaseModel):
    code: str
    name: str
    category: str
    instructor: str
    keywords: str

class CourseCreate(CourseBase):
    pass

class CourseResponse(CourseBase):
    id: int
    class Config:
        orm_mode = True
# ---------------- Sessions ----------------
class SessionBase(BaseModel):
    session_id: str
    user_email: str

class SessionCreate(SessionBase):
    pass

class Session(SessionBase):
    id: int
    started_at: datetime
    class Config:
        orm_mode = True


# ---------------- Enrollments ----------------
class EnrollmentBase(BaseModel):
    session_id: str
    course_code: str
    student_name: str
    student_email: str

class EnrollmentCreate(EnrollmentBase):
    pass

class Enrollment(EnrollmentBase):
    id: int
    enrolled_at: datetime
    class Config:
        orm_mode = True


# ---------------- Chat Messages ----------------
class ChatMessageBase(BaseModel):
    session_id: str
    message: str
    bot_response: str
    intent: str

class ChatMessageCreate(ChatMessageBase):
    pass

class ChatMessage(ChatMessageBase):
    id: int
    created_at: datetime
    class Config:
        orm_mode = True
