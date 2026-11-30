
# exception_demo.py
# This program demonstrates exception handling in Python.
# It covers raising exceptions, catching exceptions,
# using finally, and catching generic exceptions.


# --------------------------------------------------
# PART 1: CREATE THE SAFE DIVISION FUNCTION
# --------------------------------------------------

# Define a function named safe_divide.
# It accepts two parameters:
# a = the first number.
# b = the second number.
def safe_divide(a, b):

    # Check whether the second number is zero.
    # Division by zero is not allowed.
    if b == 0:

        # Raise creates an exception when the divisor is zero.
        # ValueError identifies the type of error.
        # The message explains what went wrong.
        raise ValueError("Cannot divide by zero")

    # If b is not zero, perform the division.
    result = a / b

    # Return the calculated result.
    return result


# --------------------------------------------------
# PART 2: TEST A SUCCESSFUL DIVISION
# --------------------------------------------------

# Use try to attempt the division operation.
try:

    # Call safe_divide with 20 and 5.
    result = safe_divide(20, 5)

    # Display the result returned by the function.
    print("Division result:", result)

# Catch a ValueError if one occurs.
except ValueError as error:

    # Display the error message.
    print("Error:", error)

# The finally block always executes.
finally:

    # Display a message confirming the operation has ended.
    print("Division operation completed")


# --------------------------------------------------
# PART 3: TEST DIVISION BY ZERO
# --------------------------------------------------

# Use another try block to test what happens when b is zero.
try:

    # Call safe_divide with 10 and 0.
    # This raises a ValueError because the divisor is zero.
    result = safe_divide(10, 0)

    # This line will not execute because an exception occurs above.
    print("Division result:", result)

# Catch the ValueError raised by safe_divide.
except ValueError as error:

    # Display the error message.
    print("Error:", error)

# Finally executes even though division failed.
finally:

    # Confirm that the division operation has completed.
    print("Division operation completed")


# --------------------------------------------------
# PART 4: DEMONSTRATE A GENERIC EXCEPTION
# --------------------------------------------------

# Use try to attempt an operation that may cause an error.
try:

    # The text "hello" cannot be converted into an integer.
    # This operation generates a ValueError.
    number = int("hello")

    # This line will not execute because the conversion fails.
    print("Converted number:", number)

# Exception catches general exceptions.
# It can catch different types of errors, including ValueError.
except Exception as error:

    # Display a message explaining that an error occurred.
    print("An unexpected error occurred:", error)
