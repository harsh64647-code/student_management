from fastapi import FastAPI
from database import engine, Base
import model

app = FastAPI()

Base.metadata.create_all(bind=engine)

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import engine, Base, get_db
import model
import schemas

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.post("/students")
def create_student(
    student: schemas.StudentCreate,
    db: Session = Depends(get_db)
):

    new_student = model.Student(
        name=student.name,
        age=student.age,
        branch=student.branch
    )

    db.add(new_student)

    db.commit()

    db.refresh(new_student)

    return new_student

@app.get("/students")
def get_students(db: Session = Depends(get_db)):

    students = db.query(model.Student).all()

    return students

@app.get("/students/{student_id}")
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):

    student = db.query(model.Student).filter(
        model.Student.id == student_id
    ).first()

    return student

from fastapi import HTTPException


@app.put("/students/{student_id}")
def update_student(
    student_id: int,
    updated_student: schemas.StudentCreate,
    db: Session = Depends(get_db)
):

    student = db.query(model.Student).filter(
        model.Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    student.name = updated_student.name
    student.age = updated_student.age
    student.branch = updated_student.branch

    db.commit()

    db.refresh(student)

    return student

@app.delete("/students/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):

    student = db.query(model.Student).filter(
        model.Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    db.delete(student)

    db.commit()

    return {
        "message": "Student deleted successfully"
    }