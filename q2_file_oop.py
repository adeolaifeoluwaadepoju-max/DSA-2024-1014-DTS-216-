"""
DTS 216 - PYTHON FOR DATA SCIENCE ASSIGNMENT
Question 2: File Handling & OOP
Student: ADEPOJU ADEOLE IFEOLUWA
Matric Number: DSA/2024/1014
"""

# ---------------------------------------------------------------
# 2a. Read a text file, count words, write result to another file.
#     Handle exception when file does not exist.
# ---------------------------------------------------------------

def count_words_in_file(input_filename, output_filename):
    try:
        with open(input_filename, "r") as infile:
            content = infile.read()
        words = content.split()
        word_count = len(words)

        with open(output_filename, "w") as outfile:
            outfile.write(f"Word count for '{input_filename}': {word_count}\n")

        print(f"Success! '{input_filename}' contains {word_count} words.")
        print(f"Result written to '{output_filename}'.")

    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' does not exist.")


print("Q2a. FILE HANDLING WITH EXCEPTION HANDLING")
print("=" * 40)

# Create a sample text file to demonstrate a successful read
sample_text = (
    "Python is a powerful and versatile programming language.\n"
    "It is widely used in data science, web development and automation.\n"
    "This sample file is used to demonstrate file handling in Python."
)
with open("sample.txt", "w") as f:
    f.write(sample_text)

# Case 1: file exists
count_words_in_file("sample.txt", "word_count_result.txt")

# Case 2: file does not exist - triggers exception handling
count_words_in_file("nonexistent_file.txt", "word_count_result2.txt")

# ---------------------------------------------------------------
# 2b. Student class with attributes and grade calculation
# ---------------------------------------------------------------
print("\nQ2b. STUDENT CLASS")
print("=" * 40)


class Student:
    """Represents a student with a name, roll number and marks."""

    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 70:
            return "A"
        elif self.marks >= 60:
            return "B"
        elif self.marks >= 50:
            return "C"
        elif self.marks >= 45:
            return "D"
        elif self.marks >= 40:
            return "E"
        else:
            return "F"

    def display(self):
        print(f"Name: {self.name}, Roll No: {self.roll_number}, "
              f"Marks: {self.marks}, Grade: {self.calculate_grade()}")


student1 = Student("Adepoju Adeole Ifeoluwa", "DSA/2024/1014", 82)
student1.display()

# ---------------------------------------------------------------
# 2c. Inheritance - GraduateStudent subclass
# ---------------------------------------------------------------
print("\nQ2c. INHERITANCE - GRADUATE STUDENT SUBCLASS")
print("=" * 40)


class GraduateStudent(Student):
    """A GraduateStudent extends Student with a research topic."""

    def __init__(self, name, roll_number, marks, research_topic):
        super().__init__(name, roll_number, marks)
        self.research_topic = research_topic

    def display(self):
        super().display()
        print(f"Research Topic: {self.research_topic}")


grad_student = GraduateStudent(
    "Chidera Okafor", "DSA/2024/2050", 88, "Predictive Analytics in Healthcare"
)
grad_student.display()
