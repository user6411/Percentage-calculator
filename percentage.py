# Percentage-calculator
A beginner Python program that calculates the percentage of a value relative to a total. The user inputs two numbers, and the program returns the percentage using the formula (part / total) × 100. Demonstrates the use of nested functions in Python.


a = int(input('Enter the whole part to calculate the percentage.'))
b = int(input('Enter the total:'))
c = 100

def per():
    result = (a / b) * c

    def access():
         print(f"The percentage is {result}")


    access()

per()
