from database import createDB
import CRUD.students as st
import CRUD.teachers as tc
import CRUD.classes as cls
import CRUD.subjects as sub
import CRUD.grades as gr
import CRUD.teacher_class as tcls
#import joins as j


#================== Main Section =====================

def main():
    createDB()
    print(" Database created... ")

    print("\n--- Adding Classes ---")
    cls.addClass("Math Class")
    cls.addClass("Science Class")

    print("\n--- Adding Subjects ---")
    sub.addSubject("Mathematics")
    sub.addSubject("Physics")

    print("\n--- Adding Teachers ---")
    tc.addTeacher("Mr. Smith", 2500, 1)  # Teaches Math
    tc.addTeacher("Dr. Brown", 3000, 2)  # Teaches Physics

    print("\n--- Adding Students ---")
    st.addStudent("Alice", 15, "1234567890", 1)
    st.addStudent("Bob", 16, "0987654321", 2)

    print("\n--- Adding Grades ---")
    gr.addGrade(1, 1, 95)  # Alice -> Math
    gr.addGrade(2, 2, 88)  # Bob -> Physics

    print("\n--- Linking Teachers to Classes ---")
    tcls.addClassTeacher(1, 1)  # Mr. Smith -> Math Class
    tcls.addClassTeacher(2, 2)  # Dr. Brown -> Science Class

    print("---------")
    st.getStudent(1)
    print("---------")


    print("\n--- Updating Records ---")
    st.updateStudent(1, {"name": "Alice Johnson", "age": 16})
    tc.updateTeacher(2, {"salary": 3200})

    print("\n--- After Updates ---")
    st.getStudent(1)
    tc.getTeacher(2)

    print("\n--- Deleting Records ---")
    gr.deleteGrade(2)           # delete Bob's Physics grade
    tcls.deleteClassTeacher(2)    # delete Dr. Brown's TeacherClass

    print("\n--- After Deletions ---")
    gr.getAllGrades()           # only Alice's grade should remain
    tcls.getTeacherClass(2)       # should be gone
if __name__ == "__main__":
    main()