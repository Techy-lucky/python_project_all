class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def result(self):
        return "Pass" if self.marks >= 40 else "Fail"

students = [Student("Ravi", 72), Student("Sita", 35), Student("Amit", 40)]
for s in students:
    print(s.name, s.marks, s.result())