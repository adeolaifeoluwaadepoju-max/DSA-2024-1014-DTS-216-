"""
DTS 216 - PYTHON FOR DATA SCIENCE ASSIGNMENT
Question 3: NumPy Practice
Student: ADEPOJU ADEOLE IFEOLUWA
Matric Number: DSA/2024/1014
"""

import numpy as np

np.random.seed(42)  # for reproducible results

# ---------------------------------------------------------------
# 3a. Create a 5x5 NumPy array of random integers between 1-100
# ---------------------------------------------------------------
print("Q3a. RANDOM 5x5 NUMPY ARRAY")
print("=" * 40)

arr = np.random.randint(1, 101, size=(5, 5))
print("Array:\n", arr)

# ---------------------------------------------------------------
# 3b. Indexing, slicing, boolean indexing, transpose
# ---------------------------------------------------------------
print("\nQ3b. INDEXING, SLICING, BOOLEAN INDEXING, TRANSPOSE")
print("=" * 40)

print("Element at row 0, col 0:", arr[0, 0])
print("First row:", arr[0, :])
print("First column:", arr[:, 0])
print("Sub-array (rows 0-1, cols 1-2):\n", arr[0:2, 1:3])

# Boolean indexing - filter values greater than 50
greater_than_50 = arr[arr > 50]
print("Values greater than 50:", greater_than_50)

# Transpose
transposed = arr.T
print("Transposed array:\n", transposed)

# ---------------------------------------------------------------
# 3c. Universal functions - sqrt, mean, std
# ---------------------------------------------------------------
print("\nQ3c. UNIVERSAL FUNCTIONS")
print("=" * 40)

sqrt_arr = np.sqrt(arr)
print("Square root of each element:\n", np.round(sqrt_arr, 2))

mean_val = np.mean(arr)
std_val = np.std(arr)
print(f"Mean of array: {mean_val:.2f}")
print(f"Standard deviation of array: {std_val:.2f}")
