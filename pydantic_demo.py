from pydantic import BaseModel
from typing import Optional

class Student(BaseModel):
    name:str
    age:Optional[int]
    
new_student={'name':'Dhruv','age':'23'}

student=Student(**new_student)

print(student.name)
