import os
import pandas as pd

FILE_PATH = "data/students.csv"


def save_student(student):
    # Create the data directory if it doesn't exist
    os.makedirs(os.path.dirname(FILE_PATH), exist_ok=True)

    df = pd.DataFrame([student])

    # Write header only if file is new or empty
    write_header = not os.path.exists(FILE_PATH) or os.path.getsize(FILE_PATH) == 0

    df.to_csv(
        FILE_PATH,
        mode="a",
        header=write_header,
        index=False
    )


def rank_students():
    if not os.path.exists(FILE_PATH):
        return pd.DataFrame()

    df = pd.read_csv(FILE_PATH)

    if df.empty:
        return df

    ranked = df.sort_values(
        by=["GPA", "Average_Score"],
        ascending=False
    )

    return ranked


def update_student(student_id, updated_student):
    if not os.path.exists(FILE_PATH):
        return False

    df = pd.read_csv(FILE_PATH)

    if df.empty:
        return False

    # Check if student exists
    student_index = df.index[
        df["Student_ID"] == student_id
    ]

    if len(student_index) == 0:
        return False

    # Update the student record
    df.loc[student_index[0]] = updated_student

    # Save updated records
    df.to_csv(
        FILE_PATH,
        index=False
    )

    return True