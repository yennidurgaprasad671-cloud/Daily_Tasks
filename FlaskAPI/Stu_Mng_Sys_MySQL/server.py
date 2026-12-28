# STUDENT MANAGEMENT SYSTEM (CRUD) - MySQL Version
# pip install fastapi uvicorn sqlalchemy pymysql
# Run: uvicorn server:app --reload --port 8000

import os
from typing import Generator

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session, declarative_base, sessionmaker

# Set DATABASE_URL as an environment variable in production.
DATABASE_URL = os.getenv("DATABASE_URL", "mysql+pymysql://root:root@localhost:3306/student_db")

engine = create_engine(DATABASE_URL, pool_pre_ping=True, pool_recycle=3600)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class StudentDB(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)
    gender = Column(String(20), nullable=False)
    course = Column(String(100), nullable=False)


class StudentCreate(BaseModel):
    id: int = Field(gt=0, description="Student ID must be positive")
    name: str = Field(min_length=1, max_length=100)
    age: int = Field(gt=0, le=120)
    gender: str = Field(min_length=1, max_length=20)
    course: str = Field(min_length=1, max_length=100)

    model_config = ConfigDict(str_strip_whitespace=True)


class StudentResponse(StudentCreate):
    model_config = ConfigDict(from_attributes=True)


app = FastAPI(
    title="Student Management System API",
    description="CRUD REST API using FastAPI, SQLAlchemy and MySQL.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5001", "http://localhost:5001"],
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Content-Type"],
)


@app.on_event("startup")
def create_database_tables() -> None:
    """Create the students table if it does not already exist."""
    Base.metadata.create_all(bind=engine)


def get_db() -> Generator[Session, None, None]:
    """Provide one database session per request and always close it."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_student_or_404(student_id: int, db: Session) -> StudentDB:
    student = db.query(StudentDB).filter(StudentDB.id == student_id).first()
    if student is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Student not found")
    return student


@app.get("/")
def home():
    return {"message": "Student Management System - FastAPI + MySQL", "status": "running"}


@app.post("/students", status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    existing = db.query(StudentDB).filter(StudentDB.id == student.id).first()
    if existing:
        raise HTTPException(status.HTTP_409_CONFLICT, "Student ID already exists")

    new_student = StudentDB(**student.model_dump())
    try:
        db.add(new_student)
        db.commit()
        db.refresh(new_student)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status.HTTP_409_CONFLICT, "A student with this ID already exists")
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, "Database error while adding the student")

    return {"message": "Student added successfully", "data": StudentResponse.model_validate(new_student)}


@app.get("/students")
def get_all_students(db: Session = Depends(get_db)):
    students = db.query(StudentDB).order_by(StudentDB.id.asc()).all()
    return {"count": len(students), "data": [StudentResponse.model_validate(s) for s in students]}


@app.get("/students/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    return get_student_or_404(student_id, db)


@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: StudentCreate, db: Session = Depends(get_db)):
    student = get_student_or_404(student_id, db)

    if updated_student.id != student_id:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Student ID cannot be changed")

    student.name = updated_student.name
    student.age = updated_student.age
    student.gender = updated_student.gender
    student.course = updated_student.course

    try:
        db.commit()
        db.refresh(student)
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, "Database error while updating the student")

    return {"message": "Student updated successfully", "data": StudentResponse.model_validate(student)}


@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = get_student_or_404(student_id, db)

    try:
        db.delete(student)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, "Database error while deleting the student")

    return {"message": "Student deleted successfully"}