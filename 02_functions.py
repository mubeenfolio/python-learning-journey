"""
MUBEENFOLIO | PYTHON LEARNING JOURNEY

Author: Muhammad Mubeen
Platform: Kaggle
Course: Intro to Programming
Lesson 02: Functions

Learning Reference:
https://www.kaggle.com/learn/intro-to-programming

Guided practice and additional practical exercises.
"""


# 1. DEFINING AND CALLING FUNCTIONS

def add_three(input_var):
    return input_var + 3

print("\n--- Defining and Calling Functions ---")
print(add_three(10))
print(add_three(20))
print(add_three(50))


# 2. FUNCTION NAMING

def calculate_square(number):
    return number ** 2

print("\n--- Function Naming ---")
print(calculate_square(5))


# 3. FUNCTIONS WITH LONGER CALCULATIONS

def get_pay(num_hours):
    pay_pretax = num_hours * 15
    pay_aftertax = pay_pretax * (1 - 0.12)
    return pay_aftertax

print("\n--- Weekly Paycheck ---")
print("Full-time pay:", get_pay(40))
print("Part-time pay:", get_pay(32))


# 4. VARIABLE SCOPE

hourly_wage = 15

def calculate_pay(hours):
    total_pay = hours * hourly_wage
    return total_pay

print("\n--- Variable Scope ---")
print("Global variable:", hourly_wage)
print("Calculated pay:", calculate_pay(40))

""" Local variables cannot be accessed directly outside
their function.
print(total_pay) """


# 5. FUNCTIONS WITH MULTIPLE ARGUMENTS

def calculate_net_pay(hours, wage, tax_rate):
    gross_pay = hours * wage
    return gross_pay * (1 - tax_rate)

print("\n--- Multiple Arguments ---")
print(calculate_net_pay(40, 24, 0.22))
print(calculate_net_pay(40, 15, 0.12))


# 6. FUNCTIONS WITH NO ARGUMENTS

def display_welcome():
    print("Welcome to MUBEENFOLIO")
    print("Python Learning Journey")

print("\n--- Functions with No Arguments ---")
display_welcome()


# 7. ADDITIONAL PRACTICAL APPLICATION

def calculate_total(quiz_1, quiz_2, quiz_3):
    return quiz_1 + quiz_2 + quiz_3


def calculate_percentage(obtained, maximum):
    return (obtained / maximum) * 100


def calculate_average(total, assessments):
    return total / assessments


print("\n--- Student Performance Calculator ---")

# Fictional assessment data
total = calculate_total(25, 28, 27)
percentage = calculate_percentage(total, 90)
average = calculate_average(total, 3)

print("Total marks:", total)
print("Percentage:", round(percentage, 2))
print("Average marks:", round(average, 2))


# END OF LESSON 02
