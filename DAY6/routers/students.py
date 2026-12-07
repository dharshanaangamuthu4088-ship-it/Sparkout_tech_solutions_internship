
from fastapi import APIRouter, HTTPException, status, Depends

from schemas import StudentIn, StudentOut

router = APIRouter()

students = []


def get_student_store():
    return students


@router.post(
    "/students",
    response_model=StudentOut,
    status_code=status.HTTP_201_CREATED
)
def create_student(
    student: StudentIn,
    student_store: list = Depends(get_student_store)
):

    for existing_student in student_store:
        if existing_student["name"].lower() == student.name.lower():
            raise HTTPException(
                status_code=400,
                detail="Student already exists"
            )

    student_data = student.model_dump()

    student_store.append(student_data)

    return student_data


@router.get("/students")
def get_students(
    student_store: list = Depends(get_student_store)
):

    return student_store
