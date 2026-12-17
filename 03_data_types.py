"""
MUBEENFOLIO — PYTHON LEARNING JOURNEY
Author: Muhammad Mubeen
Platform: Kaggle - Intro to Programming
Lesson 03: Data Types
"""

# 1. INTEGERS

print("\n--- Integers ---")

marks = 85
print(marks)
print(type(marks))


# 2. FLOATS

print("\n--- Floats ---")

percentage = 88.888888
print(percentage)
print(type(percentage))

# Rounding decimal values
print(round(percentage, 2))

# Division produces a float
print(22 / 7)


# 3. BOOLEANS

print("\n--- Booleans ---")

passed = True
print(passed)
print(type(passed))

print(85 >= 40)
print(25 >= 40)

# Reversing boolean values
print(not True)
print(not False)


# 4. STRINGS

print("\n--- Strings ---")

student_name = "Muhammad Mubeen"

print(student_name)
print(type(student_name))
print(len(student_name))

# Empty string
empty_string = ""
print(len(empty_string))


# 5. TYPE CONVERSION

print("\n--- Type Conversion ---")

marks_text = "85"
converted_marks = int(marks_text)

print(converted_marks)
print(type(converted_marks))

percentage_text = "88.89"
converted_percentage = float(percentage_text)

print(converted_percentage)
print(type(converted_percentage))

# Converting floats to integers
print(int(1.747))
print(int(-3.94535))


# 6. STRING OPERATIONS

print("\n--- String Operations ---")

# Concatenation
first_name = "Muhammad"
last_name = "Mubeen"

print(first_name + " " + last_name)

# Repetition
print("Python " * 3)


# 7. BOOLEAN ARITHMETIC

print("\n--- Boolean Arithmetic ---")

print(10 * True)
print(10 * False)

print(True + True)
print(True + False)

# Counting successful assessments
quiz_1_passed = True
quiz_2_passed = False
quiz_3_passed = True

total_passed = quiz_1_passed + quiz_2_passed + quiz_3_passed

print("Assessments passed:", total_passed)


# 8. PRACTICAL APPLICATION: HOUSE PRICE ESTIMATION

print("\n--- House Price Estimation ---")

def get_expected_cost(beds, baths, has_basement):
    value = 80000 + beds * 30000 + baths * 10000 + has_basement * 40000
    return value

print("House A:", get_expected_cost(1, 1, False))
print("House B:", get_expected_cost(2, 1, True))


# 9. PRACTICAL APPLICATION: ENGRAVING COST

print("\n--- Engraving Cost Calculator ---")

def cost_of_project(engraving, solid_gold):
    cost = 50 + 50 * solid_gold + len(engraving) * (7 + 3 * solid_gold)
    return cost

print("Solid gold:", cost_of_project("Charlie+Denver", True))
print("Gold plated:", cost_of_project("08/10/2000", False))


# END OF LESSON 03

print("\n====================================")
print("MUBEENFOLIO | Lesson 03 - Data Types")
print("====================================")
