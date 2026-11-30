
# --------------------------------------------------
# FUNCTION 1: GREET THE USER
# --------------------------------------------------

# Define a function called greet_user.
# The name parameter has an empty string as its default value.
# This allows the function to work even when no name is provided.
def greet_user(name=""):

    # Check if the name is empty.
    if name == "":

        # If no name is provided, print a general greeting.
        print("Hello! Welcome!")

    else:

        # If a name is provided, include it in the greeting.
        print(f"Hello, {name}! Welcome!")


# Call the greet_user function with a sample name.
greet_user("KC")

# Call the function without providing a name.
# Python will automatically use the default empty string.
greet_user()


# --------------------------------------------------
# FUNCTION 2: ADD TWO NUMBERS
# --------------------------------------------------

# Define a function that takes two numbers as parameters.
# The function adds the two numbers and returns the result.
def add_two_numbers(a, b):

    # Add the values of a and b and store the answer in result.
    result = a + b

    # Return the calculated result to the main program.
    return result


# Call the function with two sample numbers.
# Store the returned answer in a variable called sum_result.
sum_result = add_two_numbers(5, 10)

# Display the result on the screen.
print("The sum is:", sum_result)


# --------------------------------------------------
# FUNCTION 3: CHECK IF A NUMBER IS EVEN
# --------------------------------------------------

# Define a function that receives one number as a parameter.
# The function checks if the number is even or odd.
def is_even(num):

    # The modulo operator (%) calculates the remainder.
    # If the remainder after dividing by 2 is zero,
    # the number is even.
    if num % 2 == 0:

        # Return True if the number is even.
        return True

    else:

        # Return False if the number is odd.
        return False


# Call the function with an even number.
# Display the returned Boolean value.
print("4 is even:", is_even(4))

# Call the function with an odd number.
# Display the returned Boolean value.
print("5 is even:", is_even(5))
