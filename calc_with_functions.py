
# calc_with_functions.py
# This program is a calculator that uses functions.
# It performs addition, subtraction, multiplication, and division.
# It also demonstrates exception handling using try and except.


# --------------------------------------------------
# FUNCTION 1: ADDITION
# --------------------------------------------------

# Define a function named add.
# It receives two numbers as parameters.
def add(a, b):

    # Add the two numbers and store the result.
    result = a + b

    # Return the calculated result.
    return result


# --------------------------------------------------
# FUNCTION 2: SUBTRACTION
# --------------------------------------------------

# Define a function named subtract.
# It subtracts the second number from the first.
def subtract(a, b):

    # Subtract b from a.
    result = a - b

    # Return the calculated result.
    return result


# --------------------------------------------------
# FUNCTION 3: MULTIPLICATION
# --------------------------------------------------

# Define a function named multiply.
# It multiplies two numbers.
def multiply(a, b):

    # Multiply the two numbers.
    result = a * b

    # Return the calculated result.
    return result


# --------------------------------------------------
# FUNCTION 4: DIVISION
# --------------------------------------------------

# Define a function named divide.
# It divides the first number by the second number.
def divide(a, b):

    # Check whether the second number is zero.
    # Division by zero is not allowed.
    if b == 0:

        # Raise creates an exception if the divisor is zero.
        raise ValueError("Cannot divide by zero")

    # Divide a by b.
    result = a / b

    # Return the calculated result.
    return result


# --------------------------------------------------
# FUNCTION 5: CALCULATE
# --------------------------------------------------

# Define a function named calculate.
# It receives three parameters:
# a = first number
# b = second number
# op = mathematical operation selected by the user.
def calculate(a, b, op):

    # Check if the user selected addition.
    if op == "+":
        return add(a, b)

    # Check if the user selected subtraction.
    elif op == "-":
        return subtract(a, b)

    # Check if the user selected multiplication.
    elif op == "*":
        return multiply(a, b)

    # Check if the user selected division.
    elif op == "/":
        return divide(a, b)

    # If none of the operations match, return an error message.
    else:
        return "Invalid operation!"


# --------------------------------------------------
# MAIN PROGRAM
# --------------------------------------------------

# Use try to handle invalid input and calculation errors.
try:

    # Ask the user to enter the first number.
    # float() converts the input from text into a number.
    num1 = float(input("Enter the first number: "))

    # Ask the user to enter the second number.
    # Convert the input into a numeric value.
    num2 = float(input("Enter the second number: "))

    # Ask the user which mathematical operation to perform.
    op = input("Enter an operation (+, -, *, /): ")

    # Call the calculate function with the user's information.
    result = calculate(num1, num2, op)

    # Display the final result.
    print("Result:", result)


# Catch a ValueError if the user enters invalid numbers
# or if the divide function raises an error.
except ValueError as error:

    # Display the error message.
    print("Error:", error)
