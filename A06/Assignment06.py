# ------------------------------------------------------------------------------------------ #
# Title: Assignment06
# Desc: This assignment demonstrates using functions
# with structured error handling
# Change Log: (Who, When, What)
#   RRoot,1/1/2030,Created Script
#   RavenBall,5/29/2026,Created Script
# ------------------------------------------------------------------------------------------ #

import json

# Define the Data Constants
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:
    1. Register a Student for a Course.
    2. Show current data.
    3. Save data to a file.
    4. Exit the program.
-----------------------------------------
'''

FILE_NAME: str = "Enrollments.json"

# Define the Data Variables and constants
students: list = []
menu_choice: str = ''


class IO:
    """A collection of input and output functions."""

    @staticmethod
    def output_error_messages(message: str, error: Exception = None):
        """Displays custom error messages."""

        print(message)

        if error is not None:
            print("-- Technical Error Message --")
            print(error.__doc__)
            print(error.__str__())

    @staticmethod
    def output_menu(menu: str):
        """Displays the program menu."""

        print(menu)

    @staticmethod
    def input_menu_choice():
        """Gets the menu choice from the user."""

        choice = input("What would you like to do: ")
        return choice

    @staticmethod
    def output_student_courses(student_data: list):
        """Displays student registration data."""

        print("-" * 50)

        for student in student_data:
            print(f'Student {student["FirstName"]} '
                  f'{student["LastName"]} is enrolled in {student["CourseName"]}')

        print("-" * 50)

    @staticmethod
    def input_student_data(student_data: list):
        """Gets student data from the user."""

        try:
            student_first_name = input("Enter the student's first name: ")

            if not student_first_name.isalpha():
                raise ValueError("The first name should not contain numbers.")

            student_last_name = input("Enter the student's last name: ")

            if not student_last_name.isalpha():
                raise ValueError("The last name should not contain numbers.")

            course_name = input("Please enter the name of the course: ")

            student = {
                "FirstName": student_first_name,
                "LastName": student_last_name,
                "CourseName": course_name
            }

            student_data.append(student)

            print(f"You have registered {student_first_name} "
                  f"{student_last_name} for {course_name}.")

        except ValueError as e:
            IO.output_error_messages(str(e), e)

        except Exception as e:
            IO.output_error_messages(
                "Error: There was a problem with your entered data.", e
            )


class FileProcessor:
    """A collection of file processing functions."""

    @staticmethod
    def read_data_from_file(file_name: str, student_data: list):
        """Reads data from a JSON file."""

        file = None

        try:
            file = open(file_name, "r")
            student_data.extend(json.load(file))

        except Exception as e:
            IO.output_error_messages(
                "Error: There was a problem with reading the file.", e
            )

        finally:
            if file is not None and file.closed == False:
                file.close()

    @staticmethod
    def write_data_to_file(file_name: str, student_data: list):
        """Writes data to a JSON file."""

        file = None

        try:
            file = open(file_name, "w")
            json.dump(student_data, file, indent=2)

            print("The following data was saved to file!")

            IO.output_student_courses(student_data)

        except Exception as e:
            IO.output_error_messages(
                "Error: There was a problem with writing to the file.", e
            )

        finally:
            if file is not None and file.closed == False:
                file.close()


# Load file data when the program starts
FileProcessor.read_data_from_file(FILE_NAME, students)

# Present and Process the data
while True:

    IO.output_menu(MENU)

    menu_choice = IO.input_menu_choice()

    if menu_choice == "1":

        IO.input_student_data(students)

        continue

    elif menu_choice == "2":

        IO.output_student_courses(students)

        continue

    elif menu_choice == "3":

        FileProcessor.write_data_to_file(FILE_NAME, students)

        continue

    elif menu_choice == "4":

        break

    else:

        print("Please only choose option 1, 2, 3, or 4")

print("Program Ended")
