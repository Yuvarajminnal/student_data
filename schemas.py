from pydantic import BaseModel

class StudentCreate(BaseModel):
    user_id: int
    name: str
    email: str
    password: int
    maths: int
    science: int
    social: int
    english: int