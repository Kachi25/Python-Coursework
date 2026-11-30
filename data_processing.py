# This program processes student grades for different courses.
# It calculates average grades using functions, tuples, dictionaries,
# loops, and exception handling.

# --------------------------------------------------
# PART 1: CREATE A FUNCTION TO CALCULATE AVERAGES
# --------------------------------------------------

# Define a function named get_average_grade.
# It receives a tuple containing numeric grades.
def get_average_grade(grades_tuple):

    # Use try to handle possible errors during calculation.
    try:

        # Add all grades together using sum().
        total = sum(grades_tuple)

        # Count how many grades are inside the tuple.
        number_of_grades = len(grades_tuple)

        # Calculate the average.
        average = total / number_of_grades

        # Return the calculated average.
        return average

    # Catch ZeroDivisionError if the tuple is empty.
    except ZeroDivisionError:

        # Display a warning explaining that there are no grades.
        print("Warning: Cannot calculate the average because there are no grades.")

        # Return None to indicate that no average is available.
        return None


# --------------------------------------------------
# PART 2: CREATE A DICTIONARY OF COURSE GRADES
# --------------------------------------------------

# Create a dictionary called course_grades.
# Course names are the keys.
# Each value is a tuple containing the grades for that course.
course_grades = {

    # Math contains four student grades.
    "Math": (85, 90, 78, 88),

    # Science contains four student grades.
    "Science": (92, 87, 95, 89),

    # History contains three student grades.
    "History": (80, 85, 90),

    # English contains an empty tuple.
    # This is an edge case because there are no grades.
    "English": ()
}


# --------------------------------------------------
# PART 3: PROCESS EACH COURSE
# --------------------------------------------------

# Display a heading before showing the course averages.
print("Course Grade Averages")
print("---------------------")

# Use a for loop to go through every course in the dictionary.
# items() gives us the course name and its grades tuple.
for course, grades_tuple in course_grades.items():

    # Send the current course's grades to the average function.
    # Store the returned average in the variable average.
    average = get_average_grade(grades_tuple)

    # Check whether the function returned None.
    # None means an average could not be calculated.
    if average is None:

        # Display a message for a course without grades.
        print(f"The average grade for {course} is unavailable.")

    else:

        # Display the course name and its calculated average.
        # :.1f formats the average to one decimal place.
        print(f"The average grade for {course} is {average:.1f}")
