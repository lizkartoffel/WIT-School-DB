from sqlmodel import Session,select
from database import engine
from models import Student, Classroom, Subject, TeacherClass, Teacher, Grade
import json 

#================== Join Functions Section =====================

#--------------------- Forign key joins --------------------------

def getStudentWithClass(id):
    with Session(engine) as session:
        obj = session.exec(select(Student, Classroom).join(Classroom, Student.class_id == Classroom.id).where(Student.id == id)).first()
            #obj[0] is student | obj[1] is classroom    

        if obj:
            student, classroom = obj

            data={ **student.model_dump(exclude={"class_id"}), "classroom" : classroom.model_dump()}

            print(json.dumps(data, indent=4))
        else: print( "student not found")


def getTeacherWithSubject(id):
    with Session(engine) as session:
        obj = session.exec(select(Teacher,Subject).join(Subject, Teacher.subject_id == Subject.id).where(Teacher.id == id)).first()
       
        if obj:
            teacher, subject = obj

            data={ **teacher.model_dump(exclude={"subject_id"}), "subject" : subject.model_dump()}

            print(json.dumps(data, indent=4))
        else: print("teacher not found")


def getGradesWithStudents(id):
    with Session(engine) as session:
        obj = session.exec(select(Grade, Student).join(Student, Grade.student_id == Student.id).where(Grade.id == id)).first()
        
        if obj:
            grade, student = obj

            data={ **grade.model_dump(exclude={"student_id"}), "student" : student.model_dump()}

            print (json.dumps(data, indent=4))
            
        else: print("grade not found")


def getGradeWithSubject(id):
    with Session(engine) as session:
        obj = session.exec(select(Grade, Subject).join(Subject, Grade.subject_id == Subject.id).where(Grade.id == id)).first()

        if obj:
            grade, subject = obj

            data={ **grade.model_dump(exclude={"subject_id"}), "subject" : subject.model_dump()}

            print(json.dumps(data, indent=4))
        else: print("grade not found")


def getClassTeacherWithTeacher(id):
    with Session(engine) as session:
        # fetch all TeacherClass rows for this teacher
        obj = session.exec(select(TeacherClass, Teacher).join(Teacher, TeacherClass.teacher_id == Teacher.id).where(Teacher.id == id)).all()

        if obj:
            # teacher is always the same, just grab from the first pair
            _, teacher = obj[0]

            classes = [teacher_class.model_dump(exclude={"teacher_id"}) for teacher_class, _ in obj]

            data = { **teacher.model_dump(), "classes": classes}

            print(json.dumps(data, indent=4))
        else:
            print("teacher not found or not assigned to any classes")



#--------------------- Logical joins --------------------------

def getStudentWithGrades(id):
    with Session(engine) as session:
        obj = session.exec(select(Student, Grade).join(Grade, Grade.student_id == Student.id).where(Grade.id == id)).all()

        # if obj:
        #     student, grade = obj
        #     data = { **grade.model_dump(), "student" : student.model_dump(exclude={"grade_id"})}

        #     print(json.dumps(data, indent=4))

        # else: print ("student not found")

        if obj:
            student, _ = obj[0]  

            #_ is a normal variable name it means "i dont care about this value"
            #we want student but not grade (we loop through grades later anyway)

            grades = [grade.model_dump(exclude={"student_id"}) for _, grade in obj]

            data = { **student.model_dump(), "grades" : grades}

            # ** : “unpack/merge dictionary into another dictionary.”
            # _ : “ignore this value” (just a placeholder variable).

            print(json.dumps(data, indent=4))

        else: print ("student not found or not grades")



def getSubjectWithTeacher(id):
    with Session(engine) as session:
        obj = session.exec(select(Subject, Teacher).join(Teacher, Teacher.subject_id == Subject.id). where(Subject.id == id)).all()
        #obj = session.exec(select(Teacher,Subject).join(Subject, Teacher.subject_id == Subject.id).where(Teacher.id == id)).first()

        if obj:
            subject, _ = obj[0]
            teachers = [ teacher.model_dump(exclude={"subject_id"}) for _, teacher in obj ]

            data = { **subject.model_dump(), "teacher" : teachers }

            print (json.dumps(data, indent=4))

        else: print ("subject not found or no teachers")

        # if obj:
        #     subject, teacher = obj
        #     data = { **subject.model_dump(), "teacher" : teacher.model_dump(exclude={"subject_id"})}

        #     print (json.dumps(data, indent=4))

        # else: print ("subject not found")

#------------------- Nested Join ---------------------

def getStudentFullReport(id):
    with Session(engine) as session:
        obj = session.exec(select(Student).where(Student.id == id)).one_or_none()
        if not obj:
            print("student not found")
            return
        
        class_ = session.exec(select(Classroom).where(Classroom.id == obj.class_id)).one_or_none()
        grades = session.exec(select(Grade, Subject).join(Subject, Grade.subject_id == Subject.id).where(Grade.student_id == id)).all()
        
        grade_list = [{ **grade.model_dump(exclude={"student_id"}), "subject": subject.model_dump() }for grade, subject in grades]
        
        data = { 
            **obj.model_dump(exclude={"class_id"}), 
            "classroom": class_.model_dump() if class_ else None,
            "grades": grade_list
        }
        
        print(json.dumps(data, indent=4))