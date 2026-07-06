"""
DTS 216 - PYTHON FOR DATA SCIENCE ASSIGNMENT
Question 5: Functions, String Slicing, math module
Student: ADEPOJU ADEOLE IFEOLUWA
Matric Number: DSA/2024/1014
"""

import math

# ---------------------------------------------------------------
# 5a. What is a function in Python?
# ---------------------------------------------------------------
print("Q5a. WHAT IS A FUNCTION?")
print("=" * 40)
print("A function is a named, reusable block of code that performs a")
print("specific task. It can accept input values (parameters), execute")
print("a series of statements, and optionally return a result using the")
print("'return' keyword. Functions help avoid code repetition and make")
print("programs modular and easier to maintain.\n")


def greet(name):
    """Example function demonstrating a simple reusable block of code."""
    return f"Hello, {name}! Welcome to DTS 216."


print(greet("Adeole"))

# ---------------------------------------------------------------
# 5b(i). String slicing syntax [start:stop:step]
# ---------------------------------------------------------------
print("\nQ5b(i). STRING SLICING SYNTAX")
print("=" * 40)
print("Syntax: string[start:stop:step]")
print(" - start: index where the slice begins (inclusive, default 0)")
print(" - stop : index where the slice ends (exclusive, default end)")
print(" - step : the interval between characters (default 1)")

# 5b(ii). Slicing examples
print("\nQ5b(ii). SLICING EXAMPLES")
print("=" * 40)
s = "Python Programming"
print(f's = "{s}"')
print('s[0:6]    ->', s[0:6], "  # 'Python'")
print('s[7:18]   ->', s[7:18], "  # 'Programming'")
print('s[::2]    ->', s[::2], "  # every second character")
print('s[::-1]   ->', s[::-1], "  # reversed string")

# ---------------------------------------------------------------
# 5c. Demonstrate import math (math.pi)
# ---------------------------------------------------------------
print("\nQ5c. USING import math")
print("=" * 40)


def area_of_circle(radius):
    """Calculates the area of a circle using math.pi."""
    return math.pi * radius ** 2


r = 7
print(f"math.pi = {math.pi}")
print(f"Area of a circle with radius {r} = {area_of_circle(r):.2f}")
print(f"math.sqrt(64) = {math.sqrt(64)}")
print(f"math.factorial(5) = {math.factorial(5)}")
