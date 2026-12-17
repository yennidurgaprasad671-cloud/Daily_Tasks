
# ============================================================
# STUDENT MANAGEMENT SYSTEM - MongoDB Atlas + MongoEngine
# pip install fastapi uvicorn mongoengine pymongo certifi
# ============================================================

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from mongoengine import connect, Document, IntField, StringField, FloatField
import certifi
import os

# ------------------------------------------------------------
# 1. FastAPI App
# ------------------------------------------------------------

app = FastAPI()


# ------------------------------------------------------------
# 2. MongoDB Atlas Connection
# ------------------------------------------------------------

# Set your MongoDB Atlas connection string in environment variable



MONGO_URL = "mongodb+srv://yennidurgaprasad671_db_user:Prasad123@cluster0.m7l4evt.mongodb.net/"

connect(
    db="student_db",
    host=MONGO_URL,
    tls=True,
    tlsCAFile=certifi.where(),
    serverSelectionTimeoutMS=30000
)


# ------------------------------------------------------------
# 3. MongoDB Model (Students Collection)
# ------------------------------------------------------------

class StudentDB(Document):

    id = IntField(primary_key=True)
    name = StringField(required=True)
    age = IntField(required=True, min_value=1)
    course = StringField(required=True)
    marks = FloatField(required=True, min_value=0, max_value=100)

    meta = {
        "collection": "students"
    }


# ------------------------------------------------------------
# 4. Pydantic Schema
# ------------------------------------------------------------

class Student(BaseModel):

    id: int
    name: str
    age: int = Field(gt=0)
    course: str
    marks: float = Field(ge=0, le=100)


# ------------------------------------------------------------
# 5. Helper Function - Convert MongoDB Data to JSON
# ------------------------------------------------------------

def convert_student(student):

    return {
        "id": student.id,
        "name": student.name,
        "age": student.age,
        "course": student.course,
        "marks": student.marks
    }


# ------------------------------------------------------------
# 6. Home Route
# ------------------------------------------------------------

@app.get("/")
def home():

    return {
        "message": "Student Management System using MongoDB Atlas"
    }


# ------------------------------------------------------------
# TEST MONGODB CONNECTION
# ------------------------------------------------------------

@app.get("/test-db")
def test_db():

    try:
        StudentDB.objects.first()

        return {
            "status": "success",
            "message": "MongoDB connected successfully"
        }

    except Exception as e:

        print("DATABASE ERROR:", repr(e))

        return {
            "status": "failed",
            "error": repr(e)
        }



# ------------------------------------------------------------
# 7. POST - ADD STUDENT
# ------------------------------------------------------------

@app.post("/students")
def add_student(student: Student):

    # Check duplicate ID
    existing = StudentDB.objects(id=student.id).first()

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

    new_student.save()

    return {
        "message": "Student added successfully",
        "data": convert_student(new_student)
    }


# ------------------------------------------------------------
# 8. GET - GET ALL STUDENTS
# ------------------------------------------------------------

@app.get("/students")
def get_all_students():

    students = StudentDB.objects()

    data = []

    for student in students:

        data.append(convert_student(student))

    return {
        "count": len(data),
        "data": data
    }


# ------------------------------------------------------------
# 9. GET - GET STUDENT BY ID
# ------------------------------------------------------------

@app.get("/students/{student_id}")
def get_student(student_id: int):

    student = StudentDB.objects(id=student_id).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return convert_student(student)


# ------------------------------------------------------------
# 10. PUT - UPDATE STUDENT
# ------------------------------------------------------------

@app.put("/students/{student_id}")
def update_student(student_id: int, updated: Student):

    student = StudentDB.objects(id=student_id).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    # Do not allow changing the primary ID
    if updated.id != student_id:
        raise HTTPException(
            status_code=400,
            detail="Student ID cannot be changed"
        )

    student.name = updated.name
    student.age = updated.age
    student.course = updated.course
    student.marks = updated.marks

    student.save()

    return {
        "message": "Student updated successfully",
        "data": convert_student(student)
    }


# ------------------------------------------------------------
# 11. DELETE - DELETE STUDENT
# ------------------------------------------------------------

@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    student = StudentDB.objects(id=student_id).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    student.delete()

    return {
        "message": "Student deleted successfully"
    }


# ------------------------------------------------------------
# 12. RUN SERVER
# ------------------------------------------------------------

if __name__ == "__main__":

    import uvicorn

    uvicorn.run(
        "sample:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
