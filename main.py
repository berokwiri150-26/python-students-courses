import json

# def student_course_registration_system():
#     while True:
#         print("\n=== Student Data Menu")
#         print("1. Add Student")
#         print("2. View Students")
#         print("3. Search Student")
#         print("4. Add Course")
#         print("5. View Course")
#         print("6. Register Student to Course")
#         print("7. View Students in a Course")
#         print("8. View Courses for a Student")
#         print("9. Save Data")
#         print("10. Load Data")
#         print("0. Exit")

#         choice = input("Please Choose a task between 1 and 10?" )

# students = []


class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self.courses = []

    def register_course(self, course):
        if course not in self.courses:
            self .courses.append(course)

    def __str__(self):
        return f"ID {self.student_id}, Name: {self.name}"
    


class Course:
    def __init__(self,course_id, title):
        self.course_id = course_id
        self.title = title
        self.students = []

        def register_student(self, student):
             if student not in self.students:
                self.students.append(student)


                def  __str__(self):
                    return f"ID: {self.course_id}, Title: {self.title}"
                
class RegistrationSystem:
    def __init__(self):
        self.students = {}
        self.courses = {}


def add_student(self, student_id, name):
    if student_id not in self.students:
        self.students[student_id] = Student(student_id, name)
        print("Student added Successfully")
    else:
        print("Student ID already exists")


def add_course(self, course_id, title):
    if course_id not in self.course:
        self.courses[course_id] = Course(course_id, title)  
        print("Course added successfully")
    else:
        print("Course ID added successfully")



def register(self, student_id, course_id):
    if student_id in self.students and course_id in self.courses:
        student = self.students[student_id]
        course = self.courses[course_id]
        student.register_course(course)
        course.register_student(student)
        print("Registration Successful")
    else:
        print("Invalid student or course ID")


def view_students(self):
    for student in self.students.values():
        print(student)

def view_courses(self):
    for course in self.courses.values():
        print(Course)

def view_students_in_course(self, course_id):
    if course_id in self.courses:
        course = self.courses [course_id]
        for student in course.students:
            print(student)

def view_courses_of_student(self, student_id):
    if student_id in self.students:
        student = self.students[student_id]
        for course in student.courses:
            print(course)
        else:
            print("Student not found")

def search_student(self, student_id):
    return self.students.get(student_id, None)


def save_data(self, filename="data.json"):
    data = {
            "students": {sid: {"name": s.name, "courses": [c.course_id for c in s.courses]} for sid, s in self.students.items()},
            "courses": {cid: {"title": c.title, "students": [s.student_id for s in c.students]} for cid, c in self.courses.items()}
        }
    
    with open (filename, "w") as f:
        json.dump(data,f)
    print("Data saved successfully")


def load_data(self, filename= "data.json"):
    try:
        with open(filename, "r") as f:
            data = json.load(f)
            for sid, sdata in data["students"].items():
                self.students[sid] = Student(sid, sdata["name"])
            for cid, cdata in data["courses"].items():
                self.courses[cid] = Course(cid, cdata["title"])

                for sid, sdata in data["students"].items():
                    student = self.students[sid]
                    for cid in sdata["courses"]:
                        course = self.courses[cid]
                    student.register_course(course)
                    course.register_student(student)
                print("Data loaded successfully.")
    except FileNotFoundError:
            print("No saved data found.")


def main():
    system = RegistrationSystem()
    system.load_data()

    while True :
        print("\n--- Student Course Registration System ---")
        print("\n=== Student Data Menu")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Add Course")
        print("5. View Course")
        print("6. Register Student to Course")
        print("7. View Students in a Course")
        print("8. View Courses for a Student")
        print("9. Save Data")
        print("10. Load Data")
        print("0. Exit")

        choice = input("Enter choice")

        

        if choice == "1":
            sid = input("Enter student ID: ")
            name = input("Enter student name: ")
            system.add_student(sid, name)
        elif choice == "2":
            cid = input("Enter course ID: ")
            title = input("Enter course title: ")
            system.add_course(cid, title)
        elif choice == "3":
            sid = input("Enter student ID: ")
            cid = input("Enter course ID: ")
            system.register(sid, cid)
        elif choice == "4":
            system.view_students()
        elif choice == "5":
            system.view_courses()
        elif choice == "6":
            cid = input("Enter course ID: ")
            system.view_students_in_course(cid)
        elif choice == "7":
            sid = input("Enter student ID: ")
            system.view_courses_of_student(sid)
        elif choice == "8":
            sid = input("Enter student ID: ")
            student = system.search_student(sid)
            print(student if student else "Student not found.")
        elif choice == "9":
            system.save_data()
        elif choice == "0":
            system.save_data()
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()

