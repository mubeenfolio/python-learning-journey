"""
MUBEENFOLIO — STUDENT PERFORMANCE CALCULATOR v3.0
Author: Muhammad Mubeen
Learning Application: Lesson 03 - Data Types
Project Research: EduMetrics
"""

# REUSABLE FUNCTIONS

def calculate_total(quiz_1, quiz_2, quiz_3):
    return quiz_1 + quiz_2 + quiz_3


def calculate_percentage(obtained, maximum):
    return round((obtained / maximum) * 100, 2)


def calculate_average(obtained):
    return round(obtained / 3, 2)


def display_report(student_name, quiz_1, quiz_2, quiz_3):
    # Type conversion
    quiz_1 = int(quiz_1)
    quiz_2 = int(quiz_2)
    quiz_3 = int(quiz_3)

    maximum_marks = 90
    passing_marks = 12

    # Performance calculations
    total = calculate_total(quiz_1, quiz_2, quiz_3)
    percentage = calculate_percentage(total, maximum_marks)
    average = calculate_average(total)

    # Boolean assessment results
    quiz_1_passed = quiz_1 >= passing_marks
    quiz_2_passed = quiz_2 >= passing_marks
    quiz_3_passed = quiz_3 >= passing_marks

    # Boolean arithmetic
    assessments_passed = (
        quiz_1_passed + quiz_2_passed + quiz_3_passed
    )

    assessments_failed = 3 - assessments_passed

    # Formatted student report
    print("=" * 48)
    print("         STUDENT PERFORMANCE REPORT")
    print("=" * 48)

    print("Student:", student_name)
    print("-" * 48)

    print("Quiz 1:", quiz_1, "/ 30")
    print("Quiz 2:", quiz_2, "/ 30")
    print("Quiz 3:", quiz_3, "/ 30")

    print("-" * 48)

    print("Total obtained:", total, "/", maximum_marks)
    print("Percentage:", str(percentage) + "%")
    print("Average marks:", average)
    print("Assessments passed:", assessments_passed, "/ 3")
    print("Assessments failed:", assessments_failed)

    print("-" * 48)
    print("Quiz 1 passed:", quiz_1_passed)
    print("Quiz 2 passed:", quiz_2_passed)
    print("Quiz 3 passed:", quiz_3_passed)

    print("=" * 48)
    print("MUBEENFOLIO | EduMetrics Research")
    print("=" * 48)
    print()


# SAMPLE STUDENT RECORDS
# All records are fictional and used for demonstration.

display_report("Student A", "25", "28", "27")
display_report("Student B", "22", "18", "9")
display_report("Student C", "29", "30", "28")
