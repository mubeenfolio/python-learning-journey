
"""
MUBEENFOLIO | Python Learning Journey
Project: Student Performance Calculator
Version: 1.0
Author: Muhammad Mubeen
Date: December 6, 2026

A beginner-level practical application of arithmetic
operations and variables using fictional assessment data.
"""

# Sample assessment scores
quiz_1 = 25
quiz_2 = 28
quiz_3 = 27

# Assessment information
maximum_marks = 90
number_of_assessments = 3

# Calculate student performance
total_obtained = quiz_1 + quiz_2 + quiz_3
percentage = (total_obtained / maximum_marks) * 100
average_marks = total_obtained / number_of_assessments

# Display performance report
print("====================================")
print("     STUDENT PERFORMANCE REPORT")
print("====================================")

print("Quiz 1:", quiz_1)
print("Quiz 2:", quiz_2)
print("Quiz 3:", quiz_3)

print("------------------------------------")

print("Total obtained marks:", total_obtained)
print("Maximum marks:", maximum_marks)
print("Percentage:", round(percentage, 2), "%")
print("Average marks:", round(average_marks, 2))

print("====================================")
print("MUBEENFOLIO | Python Learning Journey")
print("====================================")
