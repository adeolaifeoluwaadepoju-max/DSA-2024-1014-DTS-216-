"""
DTS 216 - PYTHON FOR DATA SCIENCE ASSIGNMENT
Question 7: Object-Oriented Programming - Student Class & CGPA Classification
Student: ADEPOJU ADEOLE IFEOLUWA
Matric Number: DSA/2024/1014
"""


class Student:
    """Represents a university student with academic classification."""

    def __init__(self, name, matric_number, department, level, cgpa):
        self.name = name
        self.matric_number = matric_number
        self.department = department
        self.level = level
        self.cgpa = cgpa

    def display_information(self):
        print(f"Name: {self.name}")
        print(f"Matric Number: {self.matric_number}")
        print(f"Department: {self.department}")
        print(f"Level: {self.level}")
        print(f"CGPA: {self.cgpa}")
        print(f"Class of Degree: {self.calculate_class()}")
        print("-" * 40)

    def calculate_class(self):
        if 4.50 <= self.cgpa <= 5.00:
            return "First Class"
        elif 3.50 <= self.cgpa <= 4.49:
            return "Second Class Upper"
        elif 2.40 <= self.cgpa <= 3.49:
            return "Second Class Lower"
        elif 1.50 <= self.cgpa <= 2.39:
            return "Third Class"
        else:
            return "Pass"


# ---------------------------------------------------------------
# Create five student objects
# ---------------------------------------------------------------
students = [
    Student("Adepoju Adeole Ifeoluwa", "DSA/2024/1014", "Data Science", "200", 4.72),
    Student("Chidera Okafor", "DSA/2024/2050", "Data Science", "200", 3.85),
    Student("Blessing Eze", "DSA/2024/1102", "Data Science", "200", 2.95),
    Student("Tunde Bakare", "DSA/2024/1077", "Data Science", "200", 1.80),
    Student("Aisha Bello", "DSA/2024/1090", "Data Science", "200", 1.20),
]

print("STUDENT RECORDS AND CLASS OF DEGREE")
print("=" * 40)
for student in students:
    student.display_information()
