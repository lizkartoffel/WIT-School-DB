from sqlmodel import SQLModel, Field, create_engine, Session, select
import json 


engine = create_engine('sqlite:///database.db')

#===========================================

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

#================== Table Creation ======================

def createDB():
    SQLModel.metadata.create_all(engine)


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




#================== Subject Section =====================

def addSubject(name):
    with Session(engine) as session:
        obj = Subject(name=name)
        session.add(obj)
        session.commit()
        session.refresh(obj)
        print(obj)

def getSubject(id):
    with Session(engine) as session:
        obj = session.exec(select(Subject).where(Subject.id == id)).one_or_none()
        print(obj)

def getAllSubjects():
    with Session(engine) as session:
        obj = session.exec(select(Subject)).all()
        print(obj)

def updateSubject(id, updates: dict):
    with Session(engine) as session:
        obj = session.exec(select(Subject).where(Subject.id == id)).one_or_none()

        if not obj:
            print("subject not found to update..")
            return
        for key, value in updates.items(): 
            setattr(obj, key, value)

        session.add(obj)
        session.commit()
        session.refresh(obj)
        print (obj)

def deleteSubject(id):
    with Session(engine) as session:
        obj = session.exec(select(Subject).where(Subject.id == id)).one_or_none()
        if obj:
            session.delete(obj)
            session.commit()
            print(f"{obj} : deleted subject.")   
        else: print("Subject not found to delete")
 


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


#================== Classroom Section =====================

def addClass(name):
    with Session(engine) as session:
        obj = Classroom ( name=name )
        session.add(obj)
        session.commit()
        session.refresh(obj)
        print (obj)

def getClass(id):
    with Session(engine) as session:
        obj = session.exec(select(Classroom).where(Classroom.id == id)).one_or_none()
        print(obj)

def getAllClasses():
    with Session(engine) as session:
        obj = session.exec(select(Classroom)).all()
        print(obj)        

def updateClass(id, updates:dict):
    with Session(engine) as session:
        obj = session.exec(select(Classroom).where(Classroom.id == id )).one_or_none()

        if not obj:
            print (" class not found to update.. ")
            return  

        for key, value in updates.items():
            setattr(obj, key, value)

        session.add(obj)
        session.commit()
        session.refresh(obj)
        print(obj)

def deleteClass(id):
    with Session(engine) as session:
        obj = session.exec(select(Classroom).where(Classroom.id == id)).one_or_none()
        if obj:
            session.delete(obj)
            session.commit()
            print(f" {obj} : class deleted. ")
        else: print("class not found to delete")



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




#================== ClassTeacher Section =====================

def addClassTeacher(teacher_id, class_id):
    with Session(engine) as session:
        obj = TeacherClass(teacher_id=teacher_id, class_id=class_id) 

        session.add(obj)
        session.commit()
        session.refresh(obj)
        print(obj)

def getTeacherClass(id):
    with Session(engine) as session:
        obj = session.exec(select(TeacherClass).where(TeacherClass.id == id)).one_or_none()
        print(obj)        

def updateTeacherClass(id, updates: dict):
    with Session(engine) as session:
        obj = session.exec(select(TeacherClass).where(TeacherClass.id == id)).one_or_none()
        if not obj:
            print("teacher class not found to update..")
            return
        
        for key, value in updates.items():
            setattr(obj, key, value)

            session.add(obj)
            session.commit()
            session.refresh(obj)
            print(obj)
    

def deleteClassTeacher(id):
    with Session(engine) as session:
        obj = session.exec(select(TeacherClass).where(TeacherClass.id == id)).one_or_none()
        if obj:

            session.delete(obj)
            session.commit()

            print(f"{obj} : Teacher class deleted")
        else: print("teacher class not found to delete")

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


#================== Main Section =====================

def main():
    createDB()
    print(" Database created... ")

    print("\n--- Adding Classes ---")
    addClass("Math Class")
    addClass("Science Class")

    print("\n--- Adding Subjects ---")
    addSubject("Mathematics")
    addSubject("Physics")

    print("\n--- Adding Teachers ---")
    addTeacher("Mr. Smith", 2500, 1)  # Teaches Math
    addTeacher("Dr. Brown", 3000, 2)  # Teaches Physics

    print("\n--- Adding Students ---")
    addStudent("Alice", 15, "1234567890", 1)
    addStudent("Bob", 16, "0987654321", 2)

    print("\n--- Adding Grades ---")
    addGrade(1, 1, 95)  # Alice -> Math
    addGrade(2, 2, 88)  # Bob -> Physics

    print("\n--- Linking Teachers to Classes ---")
    addClassTeacher(1, 1)  # Mr. Smith -> Math Class
    addClassTeacher(2, 2)  # Dr. Brown -> Science Class

    print("---------")
    getStudent(1)
    print("---------")


    print("\n--- Updating Records ---")
    updateStudent(1, {"name": "Alice Johnson", "age": 16})
    updateTeacher(2, {"salary": 3200})

    print("\n--- After Updates ---")
    getStudent(1)
    getTeacher(2)

    print("\n--- Deleting Records ---")
    deleteGrade(2)           # delete Bob's Physics grade
    deleteClassTeacher(2)    # delete Dr. Brown's TeacherClass

    print("\n--- After Deletions ---")
    getAllGrades()           # only Alice's grade should remain
    getTeacherClass(2)       # should be gone

   # --- Test Joins ---
    print("\n--- Test Join Queries ---")
    getStudentWithClass(1)          # Alice with her class
    getStudentWithClass(2)          # Bob with his class
    getTeacherWithSubject(1)        # Mr. Smith with subject
    getTeacherWithSubject(2)        # Dr. Brown with subject
    getGradesWithStudents(1)        # Grade 1 with student (Alice)
    getGradesWithStudents(2)        # Grade 2 with student (Bob)
    getGradeWithSubject(1)          # Grade 1 with subject (Math)
    getGradeWithSubject(2)          # Grade 2 with subject (Physics)
    getClassTeacherWithTeacher(1)   # TeacherClass entry for Mr. Smith
    getClassTeacherWithTeacher(2)   # TeacherClass entry for Dr. Brown


 # --- Full Student Report ---
    print("\n--- Full Student Report ---")
    getStudentFullReport(1)  # Alice full report
    getStudentFullReport(2)  # Bob full report
    getStudent(40)
    getStudentFullReport(6356)
    
if __name__ == "__main__":
    main()