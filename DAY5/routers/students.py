
import csv
from pathlib import Path

from fastapi import APIRouter, HTTPException
from schemas import Student

router = APIRouter()

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "clean.csv"

DEPARTMENTS = ["AIML", "CSE", "ECE", "IT"]


def load_students():

    students = []

    try:
        with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            for index, row in enumerate(reader, start=1):

                student = {
                    "id": index,
                    "dept": DEPARTMENTS[(index - 1) % len(DEPARTMENTS)],
                    "gender": row["gender"],
                    "math_score": float(row["math score"]),
                    "reading_score": float(row["reading score"]),
                    "writing_score": float(row["writing score"]),
                    "total_score": float(row["total_score"]),
                    "average_score": float(row["average_score"])
                }

                students.append(student)

    except FileNotFoundError:
        raise HTTPException(
            status_code=500,
            detail="clean.csv file not found"
        )

    return students


@router.get("/students", response_model=list[Student])
def get_students(dept: str | None = None):

    students = load_students()

    if dept:
        students = [
            student for student in students
            if student["dept"].lower() == dept.lower()
        ]

    return students


@router.get("/students/{student_id}", response_model=Student)
def get_student(student_id: int):

    students = load_students()

    for student in students:

        if student["id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
