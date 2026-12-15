
# ============================================================
# 🎓 STUDENT MANAGEMENT SYSTEM + JWT AUTHENTICATION
# ============================================================

# ============================================================
# 📦 IMPORTS
# ============================================================

from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel, Field
from jose import JWTError, jwt
from datetime import datetime, timedelta


# ============================================================
# 🚀 CREATE FASTAPI APP
# ============================================================

app = FastAPI()


# ============================================================
# 🔐 JWT CONFIGURATION
# ============================================================

SECRET_KEY = "mysecretkey"

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE = timedelta(minutes=5)


# ============================================================
# 🧾 PYDANTIC MODELS
# ============================================================

# Student Model
class Student(BaseModel):
    name: str
    age: int = Field(gt=0)
    course: str
    marks: float = Field(ge=0, le=100)


# Login Model
class Login(BaseModel):
    username: str
    password: str


# ============================================================
# 🗃️ TEMPORARY DATABASE
# ============================================================

students = []

# Automatically generate student ID
next_id = 1


# ============================================================
# 🔐 CREATE JWT TOKEN
# ============================================================

def create_access_token(data: dict):

    # Copy incoming data
    to_encode = data.copy()

    # Create expiry time
    expire = datetime.utcnow() + ACCESS_TOKEN_EXPIRE

    # Add expiry into payload
    to_encode.update({"exp": expire})

    # Generate encoded JWT
    encoded_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return encoded_jwt


# ============================================================
# 🔐 TOKEN VALIDATION
# ============================================================

# Automatically reads Bearer token from Authorization header
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


def verify_token(token: str = Depends(oauth2_scheme)):

    try:

        # Decode and validate token
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        # Extract username
        username = payload.get("sub")

        # Check username exists
        if username is None:

            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

        return username

    except JWTError:

        raise HTTPException(
            status_code=401,
            detail="Token expired or invalid"
        )


# ============================================================
# 🏠 HOME API
# ============================================================

@app.get("/")
def home():

    return {
        "message": "Student Management System with JWT"
    }


# ============================================================
# 🔐 LOGIN API
# ============================================================

@app.post("/login")
def login(user: Login):

    # Dummy Login Credentials
    # Username = admin
    # Password = admin123

    if user.username != "admin" or user.password != "admin123":

        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    # Create JWT token
    access_token = create_access_token(
        data={"sub": user.username}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": "5 minutes"
    }


# ============================================================
# ✅ 1. POST - ADD STUDENT
# ============================================================

@app.post("/students")
def add_student(
    student: Student,
    user: str = Depends(verify_token)
):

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

    return {
        "message": "Student added successfully",
        "data": new_student
    }


# ============================================================
# ✅ 2. GET - GET ALL STUDENTS
# ============================================================

@app.get("/students")
def get_all_students(
    user: str = Depends(verify_token)
):

    return students


# ============================================================
# ✅ 3. GET - GET STUDENT BY ID
# ============================================================

@app.get("/students/{id}")
def get_student(
    id: int,
    user: str = Depends(verify_token)
):

    for student in students:

        if student["id"] == id:

            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# ============================================================
# ✅ 4. PUT - UPDATE STUDENT
# ============================================================

@app.put("/students/{id}")
def update_student(
    id: int,
    updated_student: Student,
    user: str = Depends(verify_token)
):

    for student in students:

        if student["id"] == id:

            student["name"] = updated_student.name
            student["age"] = updated_student.age
            student["course"] = updated_student.course
            student["marks"] = updated_student.marks

            return {
                "message": "Student updated successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# ============================================================
# ✅ 5. DELETE - DELETE STUDENT
# ============================================================

@app.delete("/students/{id}")
def delete_student(
    id: int,
    user: str = Depends(verify_token)
):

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


# ============================================================
# 🔥 FINAL JWT FLOW
# ============================================================

"""
LOGIN FLOW
-----------

1. Client sends username and password.
2. Login API checks credentials.
3. create_access_token() generates JWT.
4. Server returns access token.


STUDENT API ACCESS FLOW
-----------------------

1. Client calls Student API.
2. Client sends Bearer token in header.

   Authorization: Bearer eyJhbGc...

3. verify_token() executes.
4. jwt.decode() validates:
      - Secret Key
      - Expiry Time
      - Algorithm

5. If valid:
      Student API executes.

6. If invalid or expired:
      Returns 401 Unauthorized.
"""


# ============================================================
# 🌐 RUN SERVER
# ============================================================

# uvicorn sample:app --reload


# ============================================================
# 🌐 SWAGGER DOCUMENTATION
# ============================================================

# http://127.0.0.1:8000/docs
