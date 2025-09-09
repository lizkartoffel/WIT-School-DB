from sqlmodel import Session, select
from database import engine 
from models import Student

#================== Student Section =====================

def addStudent(name, age, phone_number, class_id):
    with Session(engine) as session:
        obj = Student ( name=name, age=age, phone_number=phone_number, class_id=class_id)
        session.add(obj) #puts your object into the session (it’s staged to be written).
        session.commit() #actually writes it to the database.
        session.refresh(obj) #reloads the object’s values from the database, so your Python object has the latest data.
        print(obj)


def getStudent(id):
    with Session(engine) as session:
        obj = session.exec(select(Student).where(Student.id == id)).one_or_none()
        print(obj)

def getAllStudents():
    with Session(engine) as session:
        obj = session.exec(select(Student)).all()
        print(obj)

def updateStudent(id, updates:dict):
    with Session(engine) as session:
        obj = session.exec(select(Student).where(Student.id == id)).one_or_none()
        if not obj:
            print("student not found to update..")
            return
        for key, value in updates.items(): #It returns a view object that gives you each key–value pair in the dictionary.
            setattr(obj, key, value)

        session.add(obj)
        session.commit()
        session.refresh(obj)
        print (obj)


def deleteStudent(id):
    with Session(engine) as session:
        obj = session.exec(select(Student).where(Student.id == id)).one_or_none()
        if obj:
            session.delete(obj)
            session.commit()
            print(f"{obj} : student deleted.")
        else: print("Student not found to delete")
