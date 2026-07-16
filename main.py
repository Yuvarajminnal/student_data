from fastapi import  FastAPI, Depends
from database import get_db, sessionmaker
from models import Student
from schemas import StudentCreate
from sqlalchemy.orm import Session
from typing import List, Optional


app = FastAPI()


@app.post("/students/")
def create_student(student: StudentCreate, db: sessionmaker = Depends(get_db)):

    db_student = Student(
        user_id=student.user_id,
        name=student.name,
        email=student.email,
        password=student.password,
        maths=student.maths,
        science=student.science,
        social=student.social,
        english=student.english
     )
    db = next(get_db())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student




# @app.get("/students/{user_id}")
# def read_student(user_id: int, db: sessionmaker = Depends(get_db)):
#     db = next(get_db())
#     student = db.query(Student).filter(Student.user_id == user_id).all()
#     if student is None:
#         return {"error": "Student not found"}
#     return student



# @app.get("/students/{user_id}/{name}")
# def read_student_by_id_and_name(user_id: int, name: str, db: Session = Depends(get_db)):
#     db = next(get_db())
#     student = db.query(Student).filter(Student.user_id == user_id, Student.name == name).all()
#     if student is None:
#         return {"error": "Student not found"}
#     return student


# @app.get("/students/{name}")
# def read_student_by_name( name: str, db: Session = Depends(get_db)):
#     db = next(get_db())
#     student = db.query(Student).filter(Student.name == name).all()
#     if student is None:
#         return {"error": "Student not found"}
#     return student  
# query = query.filter(Student.name.in_(names))



@app.get("/students/")
def read_all_students(name: Optional[str] = None, user_id: int = None, english: int = None, maths: int = None, science: int = None, social: int = None):
    db = next(get_db())
    if name is not None:
        names = [n.strip() for n in name.split(",")]
        students = db.query(Student).filter(Student.name.in_(names)).all()
        return students
    if user_id is not None:
        students = db.query(Student).filter(Student.user_id == user_id).all()
        return students
    if english is not None and english < 35:
        students = db.query(Student).filter(Student.english < 35).all()
        return students
    if maths is not None and maths < 35:
        students = db.query(Student).filter(Student.maths < 35).all()
        return students
    if science is not None and science < 35:
        students = db.query(Student).filter(Student.science < 35).all()
        return students
    if social is not None and social < 35:
        students = db.query(Student).filter(Student.social < 35).all()
        return students
    if name is None and user_id is None:
        students = db.query(Student).all()
        return students
    