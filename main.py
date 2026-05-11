class Person:
    def __init__(self, person_id):
        self.person_id = person_id

    def display_info(self):
        print(f"ID: {self.person_id}")

    def get_role(self):
        return "Person"


class Student(Person):
    def __init__(self, person_id):
        super().__init__(person_id)
        self.courses = []
        self.grades = {}

    def enroll(self, course):
        course.add_student(self)

    def display_info(self):
        print(f"Student  ID: {self.person_id}")

    def get_role(self):
        return "Student"


class Teacher(Person):
    def __init__(self, person_id, subject):
        super().__init__(person_id)
        self.subject = subject

    def assign_grade(self, student, course, grade):
        if course in student.courses:
            student.grades[course.name] = grade
            print(f"Teacher assigned grade {grade} for {course.name}")
        else:
            print("Student is not enrolled in this course")

    def display_info(self):
        print(f"Teacher ID: {self.person_id}, Subject: {self.subject}")

    def get_role(self):
        return "Teacher"


class Course:
    def __init__(self, name, course_id):
        self.name = name
        self.course_id = course_id
        self.students = []

    def add_student(self, student):
        if student not in self.students:
            self.students.append(student)
            student.courses.append(self)
            print(f"Student enrolled in {self.name}")
        else:
            print("Student already enrolled")

    def remove_student(self, student):
        if student in self.students:
            self.students.remove(student)
            student.courses.remove(self)
            print(f"Student removed from {self.name}")
        else:
            print("Student is not enrolled")

    def display_students(self):
        print(f"\nStudents in {self.name}:")
        if not self.students:
            print("No students")
        else:
            for student in self.students:
                print(student.person_id)

    def __str__(self):
        return f"Course: {self.name}, Students: {len(self.students)}"


class School:
    def __init__(self, name):
        self.name = name
        self.people = []

    def add_person(self, person):
        self.people.append(person)

    def display_all(self):
        print(f"\nAll people in {self.name}:")
        for person in self.people:
            person.display_info()

    def __len__(self):
        return len(self.people)

    def __str__(self):
        return f"School contains {len(self)} people"

school = School("190 high school")

student1 = Student(1)
student2 = Student(2)

teacher1 = Teacher(101, "Python")

course1 = Course("Python Basics", 201)
course2 = Course("Ai", 202)

school.add_person(student1)
school.add_person(student2)
school.add_person(teacher1)

school.display_all()

student1.enroll(course1)
student2.enroll(course1)
student1.enroll(course2)

teacher1.assign_grade(student1, course1, 95)
teacher1.assign_grade(student2, course1, 88)

course1.display_students()
course2.display_students()

print()
print(course1)
print(school)

print("Student1 grades:", student1.grades)
print("Student2 grades:", student2.grades)