from sqlmodel import Session, select
from database import engine
from models import Grade

#================== Grade Section =====================

def addGrade(student_id, subject_id, grade):
    with Session(engine) as session:
        obj = Grade(student_id=student_id, subject_id=subject_id, grade=grade) 

        session.add(obj)
        session.commit()
        session.refresh(obj)
        print(obj)

def getGrade(id):
    with Session(engine) as session:
        obj = session.exec(select(Grade).where(Grade.id == id)).one_or_none()
        print(obj)

def getAllGrades():
    with Session(engine) as session:
        obj = session.exec(select(Grade)).all()
        print(obj)

def updateGrade(id, updates: dict):
    with Session(engine) as session:
        obj = session.exec(select(Grade).where(Grade.id == id )).one_or_none()

        if not obj:
            print (" Grade not found to update..")
            return  

        for key, value in updates.items():
            setattr(obj, key, value)

        session.add(obj)
        session.commit()
        session.refresh(obj)
        print(obj)    

def deleteGrade(id):
    with Session(engine) as session:
        obj = session.exec(select(Grade).where(Grade.id == id)).one_or_none()
        if obj:
            session.delete(obj)
            session.commit()

            print(f"{obj} : Grade deleted")
        else: print ("Grade not found to delete.")

