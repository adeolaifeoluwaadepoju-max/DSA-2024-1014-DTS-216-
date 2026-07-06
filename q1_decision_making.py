"""
DTS 216 - PYTHON FOR DATA SCIENCE ASSIGNMENT
Question 1: Decision Making, Data Structures, Type Conversion, Loops
Student: ADEPOJU ADEOLE IFEOLUWA
Matric Number: DSA/2024/1014
"""

# ---------------------------------------------------------------
# 1a. Grade classifier using if-elif-else for 5 course scores
# ---------------------------------------------------------------
def classify_grade(average):
    """Return a letter grade for a given average score."""
    if average >= 70:
        grade = "A"
    elif average >= 60:
        grade = "B"
    elif average >= 50:
        grade = "C"
    elif average >= 45:
        grade = "D"
    elif average >= 40:
        grade = "E"
    else:
        grade = "F"
    return grade


def grade_five_courses(scores):
    """Accepts a list of 5 course scores, computes average and grade."""
    total = sum(scores)
    average = total / len(scores)
    grade = classify_grade(average)

    print("----- STUDENT SCORE REPORT -----")
    for i, score in enumerate(scores, start=1):
        print(f"Course {i} Score: {score}")
    print(f"Average Score: {average:.2f}")
    print(f"Grade: {grade}")
    return average, grade


print("Q1a. GRADE CLASSIFICATION SYSTEM")
print("=" * 40)
# Sample scores for five courses (could also be entered with input())
course_scores = [78, 65, 82, 55, 90]
grade_five_courses(course_scores)

course_scores_2 = [42, 38, 55, 60, 47]
print()
grade_five_courses(course_scores_2)

# ---------------------------------------------------------------
# 1b. Lists, tuples, dictionaries and sets
# ---------------------------------------------------------------
print("\nQ1b. LISTS, TUPLES, DICTIONARIES AND SETS")
print("=" * 40)

# List - ordered, mutable collection
courses_list = ["Python", "Statistics", "Database", "Machine Learning", "Calculus"]
courses_list.append("Data Visualization")
print("List (courses):", courses_list)

# Tuple - ordered, immutable collection
student_tuple = ("ADEPOJU ADEOLE IFEOLUWA", "DSA/2024/1014", "Data Science")
print("Tuple (student bio-data):", student_tuple)

# Dictionary - key-value pairs
student_dict = {
    "name": "ADEPOJU ADEOLE IFEOLUWA",
    "matric_no": "DSA/2024/1014",
    "department": "Data Science",
    "level": "200",
}
print("Dictionary (student record):", student_dict)

# Set - unordered collection of unique items
grades_set = {"A", "B", "C", "B", "A", "D"}
print("Set (unique grades obtained):", grades_set)

# ---------------------------------------------------------------
# 1c. Type conversion between int, float and string
# ---------------------------------------------------------------
print("\nQ1c. TYPE CONVERSION")
print("=" * 40)

num_int = 45
num_float = float(num_int)          # int -> float
num_str = str(num_float)            # float -> string
back_to_int = int(num_float)        # float -> int

print(f"Original int: {num_int} ({type(num_int)})")
print(f"Converted to float: {num_float} ({type(num_float)})")
print(f"Converted to string: '{num_str}' ({type(num_str)})")
print(f"Converted back to int: {back_to_int} ({type(back_to_int)})")

str_number = "123"
converted_int = int(str_number)
converted_float = float(str_number)
print(f"String '{str_number}' -> int: {converted_int}, -> float: {converted_float}")

# ---------------------------------------------------------------
# 1d. Loops and loop control statements - prime numbers 1 to 100
# ---------------------------------------------------------------
print("\nQ1d. PRIME NUMBERS BETWEEN 1 AND 100")
print("=" * 40)

primes = []
for num in range(2, 101):
    is_prime = True
    for divisor in range(2, int(num ** 0.5) + 1):
        if num % divisor == 0:
            is_prime = False
            break  # loop control statement: stop checking once a divisor is found
    if is_prime:
        primes.append(num)

print("Prime numbers between 1 and 100:")
print(primes)
print(f"Total number of primes found: {len(primes)}")
