
"""
MUBEENFOLIO | PYTHON LEARNING JOURNEY

Project: Student Performance Calculator
Version: 2.0
Author: Muhammad Mubeen
Lesson 02: Functions

A function-based performance calculator
using fictional assessment data.
"""


# 1. REUSABLE CALCULATION FUNCTIONS

def calculate_total(quiz_1, quiz_2, quiz_3):
    return quiz_1 + quiz_2 + quiz_3


def calculate_percentage(obtained, maximum):
    return (obtained / maximum) * 100


def calculate_average(total, assessments):
    return total / assessments


# 2. PERFORMANCE REPORT FUNCTION

def generate_report(student, quiz_1, quiz_2, quiz_3):
    maximum = 90
    total = calculate_total(quiz_1, quiz_2, quiz_3)
    percentage = calculate_percentage(total, maximum)
    average = calculate_average(total, 3)

    print("====================================")
    print("STUDENT PERFORMANCE REPORT | v2.0")
    print("====================================")
    print("Student:", student)
    print("Quiz 1:", quiz_1)
    print("Quiz 2:", quiz_2)
    print("Quiz 3:", quiz_3)
    print("------------------------------------")
    print("Obtained marks:", total)
    print("Maximum marks:", maximum)
    print("Percentage:", round(percentage, 2), "%")
    print("Average marks:", round(average, 2))
    print("====================================")
    print()


# 3. TESTING WITH FICTIONAL STUDENT DATA

generate_report("Student A", 25, 28, 27)
generate_report("Student B", 22, 24, 26)
generate_report("Student C", 29, 30, 28)

print("MUBEENFOLIO | Python Learning Journey")
