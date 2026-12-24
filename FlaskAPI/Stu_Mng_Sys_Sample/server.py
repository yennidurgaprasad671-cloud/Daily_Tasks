
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5001",
        "http://localhost:5001"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Student input model
class Student(BaseModel):
    name: str
    age: int = Field(gt=0)
    course: str
    marks: float = Field(ge=0, le=100)


# Temporary storage (No database)
students = []

# Automatically generate student ID
next_id = 1


# 1. POST - Add Student
@app.post("/students")
def add_student(student: Student):
    global next_id

    new_student = {
        "id": next_id,
        "name": student.name,
        "age": student.age,
        "course": student.course,
        "marks": student.marks
    }

    students.append(new_student)
    next_id += 1

    return {"message": "Student added successfully"}


# 2. GET - Get All Students
@app.get("/students")
def get_all_students():
    return students


# 3. GET - Get Student By ID
@app.get("/students/{id}")
def get_student(id: int):

    for student in students:
        if student["id"] == id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# 4. PUT - Update Student
@app.put("/students/{id}")
def update_student(id: int, updated_student: Student):

    for student in students:
        if student["id"] == id:

            student["name"] = updated_student.name
            student["age"] = updated_student.age
            student["course"] = updated_student.course
            student["marks"] = updated_student.marks

            return {"message": "Student updated successfully"}

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# 5. DELETE - Delete Student
@app.delete("/students/{id}")
def delete_student(id: int):

    for index, student in enumerate(students):
        if student["id"] == id:

            students.pop(index)

            return {
                "message": "Student deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
