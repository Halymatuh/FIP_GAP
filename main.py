from grade_processor import calculate_average, calculate_grade, calculate_gpa
from data_processor import save_student, rank_students, update_student
from ai_feedback import generate_feedback


students = []


def get_valid_input(prompt, input_type=float, min_val=None, max_val=None):
    """Safely get and validate numeric input."""

    while True:
        try:
            value = input_type(input(prompt))

            if min_val is not None and value < min_val:
                print(f"Value must be at least {min_val}.")
                continue

            if max_val is not None and value > max_val:
                print(f"Value must be at most {max_val}.")
                continue

            return value

        except ValueError:
            print("Invalid input. Please enter a valid value.")


def get_non_empty_input(prompt):
    """Ensure input is not empty."""

    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("This field cannot be empty.")


def load_students():
    """Load existing students from the CSV file."""

    try:
        ranking = rank_students()

        if ranking.empty:
            return []

        return ranking.to_dict("records")

    except Exception:
        return []


def add_student():
    """Add a new student."""

    print("\n" + "=" * 30)
    print("Enter Student Details")
    print("=" * 30)

    student_id = get_non_empty_input("Enter Student ID: ")

    # Check existing records
    existing_students = load_students()

    for student in existing_students:
        if student["Student_ID"] == student_id:
            print(f"\nError: Student ID '{student_id}' already exists.")
            return

    name = get_non_empty_input("Enter Student Name: ")

    number_of_courses = get_valid_input(
        "Enter Number of Courses: ",
        int,
        min_val=1
    )

    scores = []

    for i in range(number_of_courses):

        print(f"\n--- Course {i + 1} ---")

        course_name = get_non_empty_input(
            "Enter Course Name: "
        )

        score = get_valid_input(
            "Enter Score (0-100): ",
            float,
            min_val=0,
            max_val=100
        )

        scores.append(score)

    average = calculate_average(scores)
    grade = calculate_grade(average)
    gpa = calculate_gpa(average)

    student = {
        "Student_ID": student_id,
        "Name": name,
        "Average_Score": average,
        "Grade": grade,
        "GPA": gpa
    }

    save_student(student)

    print("\nStudent record saved successfully!")

    print("\n==============================")
    print("Academic Result")
    print("==============================")
    print(f"Student ID: {student_id}")
    print(f"Name: {name}")
    print(f"Average Score: {average:.2f}")
    print(f"Grade: {grade}")
    print(f"GPA: {gpa}/5.0")


def display_results():
    """Display all student results."""

    ranking = rank_students()

    if ranking.empty:
        print("\nNo student records found.")
        return

    print("\n==============================")
    print("Academic Grade Reports")
    print("==============================")

    for _, student in ranking.iterrows():

        feedback = generate_feedback(
            student["GPA"],
            student["Grade"]
        )

        print(f"""
Student ID: {student['Student_ID']}
Name: {student['Name']}
Average Score: {student['Average_Score']:.2f}
Grade: {student['Grade']}
GPA: {student['GPA']}/5.0

AI Feedback:
{feedback}

------------------------------
""")


def display_ranking():
    """Display students according to GPA and average score."""

    ranking = rank_students()

    if ranking.empty:
        print("\nNo student records found.")
        return

    print("\n==============================")
    print("Student Ranking")
    print("==============================")

    for position, (_, student) in enumerate(
        ranking.iterrows(),
        start=1
    ):

        print(
            f"{position}. "
            f"{student['Name']} - "
            f"GPA: {student['GPA']:.2f}/5.0 - "
            f"Average: {student['Average_Score']:.2f}"
        )


def edit_student():
    """Allow the user to select and update a student."""

    ranking = rank_students()

    if ranking.empty:
        print("\nNo student records found.")
        return

    students_list = ranking.to_dict("records")

    print("\n==============================")
    print("Update Student Record")
    print("==============================")

    print("\nAvailable Students:")

    for index, student in enumerate(
        students_list,
        start=1
    ):
        print(
            f"{index}. "
            f"{student['Student_ID']} - "
            f"{student['Name']}"
        )

    choice = get_valid_input(
        "\nSelect student to update: ",
        int,
        min_val=1,
        max_val=len(students_list)
    )

    selected_student = students_list[choice - 1]

    student_id = selected_student["Student_ID"]

    print(
        f"\nSelected Student: "
        f"{selected_student['Name']}"
    )

    print("\nWhat would you like to update?")
    print("1. Update Name")
    print("2. Update Scores")
    print("3. Cancel")

    update_choice = input(
        "Choose an option: "
    ).strip()

    if update_choice == "1":

        new_name = get_non_empty_input(
            "Enter New Name: "
        )

        updated_student = {
            "Student_ID": student_id,
            "Name": new_name,
            "Average_Score": selected_student["Average_Score"],
            "Grade": selected_student["Grade"],
            "GPA": selected_student["GPA"]
        }

        success = update_student(
            student_id,
            updated_student
        )

        if success:
            print("\nStudent name updated successfully!")
        else:
            print("\nUnable to update student.")

    elif update_choice == "2":

        number_of_courses = get_valid_input(
            "Enter Number of Courses: ",
            int,
            min_val=1
        )

        scores = []

        for i in range(number_of_courses):

            print(f"\n--- Course {i + 1} ---")

            course_name = get_non_empty_input(
                "Enter Course Name: "
            )

            score = get_valid_input(
                "Enter New Score (0-100): ",
                float,
                min_val=0,
                max_val=100
            )

            scores.append(score)

        average = calculate_average(scores)
        grade = calculate_grade(average)
        gpa = calculate_gpa(average)

        updated_student = {
            "Student_ID": student_id,
            "Name": selected_student["Name"],
            "Average_Score": average,
            "Grade": grade,
            "GPA": gpa
        }

        success = update_student(
            student_id,
            updated_student
        )

        if success:
            print("\nStudent scores updated successfully!")

            print("\nUpdated Result")
            print("------------------------------")
            print(f"Name: {selected_student['Name']}")
            print(f"Average Score: {average:.2f}")
            print(f"Grade: {grade}")
            print(f"GPA: {gpa}/5.0")

        else:
            print("\nUnable to update student.")

    elif update_choice == "3":

        print("\nUpdate cancelled.")

    else:

        print("\nInvalid option.")


def main():
    """Main application menu."""

    while True:

        print("""
==============================
Academic Grade Processor
==============================

1. Add Student
2. View Results
3. View Ranking
4. Update Student
5. Exit
""")

        choice = input(
            "Choose an option: "
        ).strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            display_results()

        elif choice == "3":
            display_ranking()

        elif choice == "4":
            edit_student()

        elif choice == "5":
            print(
                "\nClosing Academic Grade Processor. Goodbye!"
            )
            break

        else:
            print(
                "\nInvalid option. "
                "Please enter 1, 2, 3, 4, or 5."
            )


if __name__ == "__main__":
    main()