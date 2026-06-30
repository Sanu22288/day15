class Student:
    def __init__(self, name, roll_no, course):
        self.name = name
        self.roll_no = roll_no
        self.course = course

    def display(self):
        print("Student Details:")
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Course:", self.course)


class CollegeStudent(Student):
    def __init__(self, name, roll_no, course, semester):
        super().__init__(name, roll_no, course)
        self.semester = semester

    def display(self):
        super().display()
        print("Semester:", self.semester)


s1 = CollegeStudent("Sanika", 101, "BCA", 2)

s1.display()
