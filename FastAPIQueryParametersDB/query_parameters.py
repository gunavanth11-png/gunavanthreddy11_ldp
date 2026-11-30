
from fastapi import FastAPI, Query
from typing import Optional

app = FastAPI(title="Query Parameters Practical")

students = [
    {"id": 1, "name": "Rahul", "age": 21, "course": "Python"},
    {"id": 2, "name": "Priya", "age": 22, "course": "Java"},
    {"id": 3, "name": "Amit", "age": 23, "course": "Python"},
    {"id": 4, "name": "Sneha", "age": 24, "course": "FastAPI"},
    {"id": 5, "name": "Kiran", "age": 22, "course": "Java"}
]


@app.get("/")
def home():
    return {"message": "Query Parameters API is running"}


@app.get("/students/by-name")
def get_student(name: str):
    return {"students": [s for s in students if s["name"].lower() == name.lower()]}


@app.get("/students/search")
def search_students(name: Optional[str] = None):
    return {
        "students": [
            s for s in students
            if not name or name.lower() in s["name"].lower()
        ]
    }


@app.get("/students/by-course")
def get_by_course(course: str = "Python"):
    return {"students": [s for s in students if s["course"].lower() == course.lower()]}


@app.get("/students/filter")
def filter_students(
        name: Optional[str] = None,
        age: Optional[int] = None,
        course: Optional[str] = None
):
    return {
        "students": [
            s for s in students
            if (not name or name.lower() in s["name"].lower())
               and (age is None or s["age"] == age)
               and (not course or s["course"].lower() == course.lower())
        ]
    }


@app.get("/students/details")
def student_details(
        student_id: int,
        active: bool = True,
        rating: float = 4.5
):
    return {"student_id": student_id, "active": active, "rating": rating}


@app.get("/students/validate")
def validate_student(
        name: str = Query(..., min_length=2, max_length=30),
        age: int = Query(..., ge=18, le=60)
):
    return {"name": name, "age": age, "message": "Validation successful"}


@app.get("/students/age-range")
def age_range(
        min_age: int = Query(18, ge=1, le=100),
        max_age: int = Query(60, ge=1, le=100)
):
    if min_age > max_age:
        return {"message": "Minimum age cannot exceed maximum age"}

    return {
        "students": [
            s for s in students
            if min_age <= s["age"] <= max_age
        ]
    }


@app.get("/students/course-search")
def course_search(course: str = Query(..., min_length=2, max_length=20)):
    return {
        "students": [
            s for s in students
            if course.lower() in s["course"].lower()
        ]
    }


@app.get("/students")
def get_students(
        skip: int = Query(0, ge=0),
        limit: int = Query(2, ge=1, le=5)
):
    return {
        "total_students": len(students),
        "skip": skip,
        "limit": limit,
        "students": students[skip:skip + limit]
    }
