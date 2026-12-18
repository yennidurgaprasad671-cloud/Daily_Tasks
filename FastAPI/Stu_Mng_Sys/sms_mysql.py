
# ============================================================
# STUDENT MANAGEMENT SYSTEM (CRUD) - MySQL Version
# pip install fastapi uvicorn sqlalchemy pymysql
# ============================================================

from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, ConfigDict
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker, Session

# ------------------------------------------------------------
# APP
# ------------------------------------------------------------

app = FastAPI()

# ------------------------------------------------------------
# MYSQL CONFIGURATION
# ------------------------------------------------------------

DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/student_db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

# ------------------------------------------------------------
# TABLE MODEL
# ------------------------------------------------------------

class StudentDB(Base):

    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    age = Column(Integer)
    course = Column(String(100))
    marks = Column(Float)


# Create table
Base.metadata.create_all(bind=engine)

# ------------------------------------------------------------
# PYDANTIC SCHEMA
# ------------------------------------------------------------

class Student(BaseModel):

    id: int
    name: str
    age: int
    course: str
    marks: float

    model_config = ConfigDict(from_attributes=True)


# ------------------------------------------------------------
# DATABASE DEPENDENCY
# ------------------------------------------------------------

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# ------------------------------------------------------------
# HOME
# ------------------------------------------------------------

@app.get("/")
def home():

    return {
        "message": "Student Management System - FastAPI + MySQL"
    }


# ------------------------------------------------------------
# CREATE STUDENT
# ------------------------------------------------------------

@app.post("/students")
def create_student(student: Student, db: Session = Depends(get_db)):

    existing = db.query(StudentDB).filter(
        StudentDB.id == student.id
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Student ID already exists"
        )

    new_student = StudentDB(
        id=student.id,
        name=student.name,
        age=student.age,
        course=student.course,
        marks=student.marks
    )

    db.add(new_student)

    db.commit()

    db.refresh(new_student)

    return {
        "message": "Student added successfully",
        "data": new_student
    }


# ------------------------------------------------------------
# READ ALL STUDENTS
# ------------------------------------------------------------

@app.get("/students")
def get_all_students(db: Session = Depends(get_db)):

    students = db.query(StudentDB).all()

    return {
        "count": len(students),
        "data": students
    }


# ------------------------------------------------------------
# READ ONE STUDENT
# ------------------------------------------------------------

@app.get("/students/{student_id}")
def get_student(student_id: int, db: Session = Depends(get_db)):

    student = db.query(StudentDB).filter(
        StudentDB.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# ------------------------------------------------------------
# UPDATE STUDENT
# ------------------------------------------------------------

@app.put("/students/{student_id}")
def update_student(
    student_id: int,
    updated: Student,
    db: Session = Depends(get_db)
):

    student = db.query(StudentDB).filter(
        StudentDB.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    if updated.id != student_id:
        raise HTTPException(
            status_code=400,
            detail="Student ID cannot be changed"
        )

    student.name = updated.name
    student.age = updated.age
    student.course = updated.course
    student.marks = updated.marks

    db.commit()

    db.refresh(student)

    return {
        "message": "Student updated successfully",
        "data": student
    }


# ------------------------------------------------------------
# DELETE STUDENT
# ------------------------------------------------------------

@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):

    student = db.query(StudentDB).filter(
        StudentDB.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    db.delete(student)

    db.commit()

    return {
        "message": "Student deleted successfully"
    }
