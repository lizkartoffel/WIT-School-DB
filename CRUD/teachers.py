from sqlmodel import Session, select
from database import engine
from models import Teacher

#================== Teacher Section =====================

def addTeacher(name, salary, subject_id):
    with Session(engine) as session:
        obj = Teacher (name=name, salary=salary, subject_id=subject_id)
        session.add(obj)
        session.commit()
        session.refresh(obj)
        print(obj)

def getTeacher(id):
    with Session(engine) as session:
        obj = session.exec(select(Teacher).where(Teacher.id == id)).one_or_none()
        print (obj)

#get All teachers
def getAllTeachers():
    with Session(engine) as session:
        obj = session.exec(select(Teacher)).all()
        print(obj)
#getAllTeachers()

def updateTeacher(id, updates:dict):
    with Session(engine) as session:
        obj = session.exec(select(Teacher).where(Teacher.id == id)).one_or_none()
        if not obj:
            print("teacher not found to update..")
            return
        for key, value in updates.items():
            setattr(obj, key, value)

        session.add(obj)
        session.commit()
        session.refresh(obj)
        print(obj)

def deleteTeacher(id):
    with Session(engine) as session:
        obj = session.exec(select(Teacher).where(Teacher.id == id)).one_or_none()
        if obj:
            session.delete(obj)
            session.commit()

            print(f"{obj} : teacher deleted. ")
        else: print("teacher not found to delete")
