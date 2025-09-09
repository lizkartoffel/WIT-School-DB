from sqlmodel import SQLModel, Field

#table creation

class Classroom (SQLModel, table=True):
    id :  int | None = Field(primary_key=True, default=None)
    name :  str

class Student (SQLModel, table=True):
    id :  int | None = Field(primary_key=True, default=None)
    name : str
    age : int
    phone_number : str | None = None
    class_id :  int = Field(foreign_key="classroom.id") #SQLModel uses the lowercase version of your class name (Subject → subject)

class Subject (SQLModel, table=True):
    id :  int | None = Field(primary_key=True, default=None)
    name : str
    
class Teacher (SQLModel, table=True):
    id :  int | None = Field(primary_key=True, default=None)
    name : str
    salary : float
    subject_id : int = Field(foreign_key="subject.id") #"class_name.coloum_name"

class TeacherClass(SQLModel, table=True):
    id : int | None = Field(primary_key=True, default=None)
    teacher_id : int = Field(foreign_key="teacher.id")
    class_id : int = Field(foreign_key="classroom.id")

class Grade (SQLModel, table=True):
    id :  int | None = Field(primary_key=True, default=None)
    student_id : int = Field(foreign_key="student.id")
    subject_id : int = Field(foreign_key="subject.id")
    grade : int 
