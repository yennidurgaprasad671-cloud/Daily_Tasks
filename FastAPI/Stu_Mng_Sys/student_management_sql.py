from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker, Session

app = FastAPI()

# ============================================================
# STUDENT MANAGEMENT SYSTEM - SQLite Database Version
# ============================================================

# ------------------------------------------------------------
# 1. Database Configuration
# ------------------------------------------------------------
DATABASE_URL = "sqlite:///./students.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


# ------------------------------------------------------------
# 2. Database Model (Students Table)
# ------------------------------------------------------------
class StudentDB(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    course = Column(String, nullable=False)
    marks = Column(Float, nullable=False)


# Create the students table automatically
Base.metadata.create_all(bind=engine)


# ------------------------------------------------------------
# 3. Pydantic Input / Output Model
# ------------------------------------------------------------
class Student(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name: str
    age: int = Field(gt=0)
    course: str
    marks: float = Field(ge=0, le=100)


# ------------------------------------------------------------
# 4. Dependency - Database Session
# ------------------------------------------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ------------------------------------------------------------
# 5. HOME ROUTE
# ------------------------------------------------------------
@app.get("/")
def home():
    return {"message": "Student Management System with SQLite Database"}


# ------------------------------------------------------------
# 6. POST - Add Student
# ------------------------------------------------------------
@app.post("/students")
def add_student(student: Student, db: Session = Depends(get_db)):

    new_student = StudentDB(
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
# 7. GET - Get All Students
# ------------------------------------------------------------
@app.get("/students")
def get_all_students(db: Session = Depends(get_db)):

    students = db.query(StudentDB).all()

    return {
        "count": len(students),
        "data": students
    }


# ------------------------------------------------------------
# 8. GET - Get Student By ID
# ------------------------------------------------------------
@app.get("/students/{id}")
def get_student(id: int, db: Session = Depends(get_db)):

    student = db.query(StudentDB).filter(StudentDB.id == id).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# ------------------------------------------------------------
# 9. PUT - Update Student
# ------------------------------------------------------------
@app.put("/students/{id}")
def update_student(
    id: int,
    updated_student: Student,
    db: Session = Depends(get_db)
):

    student = db.query(StudentDB).filter(StudentDB.id == id).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    student.name = updated_student.name
    student.age = updated_student.age
    student.course = updated_student.course
    student.marks = updated_student.marks

    db.commit()
    db.refresh(student)

    return {
        "message": "Student updated successfully",
        "data": student
    }


# ------------------------------------------------------------
# 10. DELETE - Delete Student
# ------------------------------------------------------------
@app.delete("/students/{id}")
def delete_student(id: int, db: Session = Depends(get_db)):

    student = db.query(StudentDB).filter(StudentDB.id == id).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    db.delete(student)
    db.commit()

    return {"message": "Student deleted successfully"}


# ------------------------------------------------------------
# RUN SERVER
# ------------------------------------------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("sample:app", host="127.0.0.1", port=8000, reload=True)
