"""
DTS 216 - PYTHON FOR DATA SCIENCE ASSIGNMENT
Question 4: type(), Operator Precedence, break vs continue
Student: ADEPOJU ADEOLE IFEOLUWA
Matric Number: DSA/2024/1014
"""

# ---------------------------------------------------------------
# 4a. Purpose of the type() function
# ---------------------------------------------------------------
print("Q4a. THE type() FUNCTION")
print("=" * 40)
print("Purpose: type() returns the data type (class) of a given object.")
print("It is used to check what kind of value a variable holds, which")
print("is useful for debugging and for writing type-dependent logic.\n")

print("type(10)      ->", type(10))
print("type(10.5)    ->", type(10.5))
print("type(True)    ->", type(True))
print('type("hello") ->', type("hello"))

# ---------------------------------------------------------------
# 4b. Operator precedence
# ---------------------------------------------------------------
print("\nQ4b. OPERATOR PRECEDENCE")
print("=" * 40)
print("Python evaluates expressions using operator precedence rules:")
print("1. Parentheses ()          - highest precedence")
print("2. Exponentiation **")
print("3. Multiplication *, Division /, Floor Division //, Modulus %")
print("4. Addition +, Subtraction -   - lowest precedence")
print()
expression_result = 3 + 4 * 2 ** 2 - 1
print("Expression: 3 + 4 * 2 ** 2 - 1")
print("Step 1 (** first): 2 ** 2 = 4  ->  3 + 4 * 4 - 1")
print("Step 2 (* next):   4 * 4 = 16  ->  3 + 16 - 1")
print("Step 3 (+ and - left to right): 3 + 16 - 1 = 18")
print("Result:", expression_result)

# ---------------------------------------------------------------
# 4c. break vs continue
# ---------------------------------------------------------------
print("\nQ4c. BREAK vs CONTINUE")
print("=" * 40)
print("break    -> terminates the loop entirely, execution jumps to the")
print("            first statement after the loop.")
print("continue -> skips the rest of the current iteration only, and")
print("            moves to the next iteration of the loop.\n")

print("(ii) Loop from 1 to 10 that SKIPS 5 using continue:")
for i in range(1, 11):
    if i == 5:
        continue
    print(i, end=" ")
print()

print("\n(iii) Loop that STOPS at 5 using break:")
for i in range(1, 11):
    if i == 5:
        break
    print(i, end=" ")
print()
