"""
DTS 216 - PYTHON FOR DATA SCIENCE ASSIGNMENT
Question 6: String Manipulation with Pandas & Visualization
Student: ADEPOJU ADEOLE IFEOLUWA
Matric Number: DSA/2024/1014
"""

import pandas as pd
import matplotlib
matplotlib.use("Agg")  # render plots to file without a display
import matplotlib.pyplot as plt

# ---------------------------------------------------------------
# Create a sample student dataset
# ---------------------------------------------------------------
data = {
    "Name": ["ADEOLE Ifeoluwa", "CHIDERA Okafor", "BLESSING Eze",
              "TUNDE Bakare", "AISHA Bello", "SAMUEL Johnson"],
    "Email": ["ADEOLE.IFEOLUWA@GMAIL.COM", "chidera.okafor@YAHOO.com",
              "Blessing.Eze@outlook.com", "tunde.bakare@gmail.com",
              "aisha.bello@unn.edu.ng", "samuel.johnson@yahoo.com"],
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Marks": [65, 70, 55, 82, 60, 90],
    "Math": [78, 65, 55, 88, 70, 92],
    "Science": [82, 60, 58, 91, 66, 89],
}
df = pd.DataFrame(data)
df.to_csv("student_dataset.csv", index=False)

print("Q6a. PANDAS STRING FUNCTIONS")
print("=" * 40)
print("Original dataset:\n", df[["Name", "Email"]], "\n")

# Convert all names to lowercase
df["Name_lower"] = df["Name"].str.lower()

# Extract domain names from email addresses
df["Email_domain"] = df["Email"].str.lower().str.extract(r"@([\w\.-]+)")

print("Names converted to lowercase:\n", df[["Name", "Name_lower"]], "\n")
print("Extracted email domains:\n", df[["Email", "Email_domain"]])

# ---------------------------------------------------------------
# Q6b. Visualizations
# ---------------------------------------------------------------
print("\nQ6b. VISUALIZATIONS")
print("=" * 40)

# 1. Line plot of student marks over time
plt.figure(figsize=(7, 5))
plt.plot(df["Month"], df["Marks"], marker="o", color="tab:blue")
plt.title("Student Marks Over Time")
plt.xlabel("Month")
plt.ylabel("Marks")
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("plot_line_marks_over_time.png", dpi=150)
plt.close()
print("Saved: plot_line_marks_over_time.png")

# 2. Histogram of marks distribution
plt.figure(figsize=(7, 5))
plt.hist(df["Marks"], bins=5, color="tab:orange", edgecolor="black")
plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("plot_histogram_marks.png", dpi=150)
plt.close()
print("Saved: plot_histogram_marks.png")

# 3. Scatter plot comparing math vs science scores
plt.figure(figsize=(7, 5))
plt.scatter(df["Math"], df["Science"], color="tab:green")
plt.title("Math vs Science Scores")
plt.xlabel("Math Score")
plt.ylabel("Science Score")
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("plot_scatter_math_vs_science.png", dpi=150)
plt.close()
print("Saved: plot_scatter_math_vs_science.png")

print("\nAll plots generated successfully.")
