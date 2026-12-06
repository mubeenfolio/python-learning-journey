"""
MUBEENFOLIO | PYTHON LEARNING JOURNEY

Author: Muhammad Mubeen
Platform: Kaggle
Course: Intro to Programming
Lesson 01: Arithmetic and Variables
Date: December 6, 2026

Learning Reference:
https://www.kaggle.com/learn/intro-to-programming

This file contains guided practice examples adapted from
Kaggle's tutorial and additional practical exercises.
"""


# 1. PRINTING

print("Hello, world!")
print("Welcome to MUBEENFOLIO")
print("Building Skills. Sharing Knowledge. Creating Impact.")


# 2. ARITHMETIC OPERATIONS

print("\n--- Arithmetic Operations ---")

# Addition
print(1 + 2)

# Subtraction
print(9 - 5)

# Multiplication
print(2 * 4)

# Division
print(6 / 3)

# Exponentiation
print(3 ** 2)

# Order of operations (PEMDAS)
print(((1 + 3) * (9 - 2) / 2) ** 2)


# 3. COMMENTS

print("\n--- Comments ---")

# Comments explain the code and are ignored by Python.

# Multiply 3 by 2
print(3 * 2)


# 4. CREATING VARIABLES

print("\n--- Creating Variables ---")

test_var = 4 + 5
print(test_var)

# Additional practice
student_name = "Muhammad Mubeen"
obtained_marks = 85
total_marks = 100

print(student_name)
print(obtained_marks)
print(total_marks)


# 5. MANIPULATING VARIABLES

print("\n--- Manipulating Variables ---")

my_var = 3
print(my_var)

# Replace the previous value
my_var = 100
print(my_var)

# Increase the current value by 3
my_var = my_var + 3
print(my_var)


# 6. USING MULTIPLE VARIABLES

print("\n--- Using Multiple Variables ---")

num_years = 4
days_per_year = 365
hours_per_day = 24
mins_per_hour = 60
secs_per_min = 60

# Calculate the number of seconds in four years
total_secs = secs_per_min * mins_per_hour * hours_per_day * days_per_year * num_years

print(total_secs)

# Update the calculation to estimate leap years
days_per_year = 365.25

total_secs = secs_per_min * mins_per_hour * hours_per_day * days_per_year * num_years

print(total_secs)


# 7. DEBUGGING

print("\n--- Debugging ---")

# Incorrect variable name causes a NameError.
# print(hours_per_dy)

# Correct variable name
print(hours_per_day)


# ADDITIONAL PRACTICAL APPLICATION

print("\n--- Student Performance Calculator ---")

quiz_1 = 25
quiz_2 = 28
quiz_3 = 27

total_obtained = quiz_1 + quiz_2 + quiz_3
maximum_marks = 90

percentage = (total_obtained / maximum_marks) * 100
average_marks = total_obtained / 3

print("Total obtained marks:", total_obtained)
print("Maximum marks:", maximum_marks)
print("Percentage:", percentage)
print("Average marks:", average_marks)


# END OF LESSON 01
