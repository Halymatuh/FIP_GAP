# FIP_GAP
Final Internship Project on Python Beginner Course
# Academic Grade Processor

Overview

Academic Grade Processor is a Python-based student academic performance system that accepts student details and assessment scores, calculates grades and GPA using the Nigerian 5.0 grading standard, ranks students, and provides AI-powered study feedback.

Statement of Problem

Processing student academic results manually can be time-consuming and may lead to calculation errors. Ranking students and providing useful academic feedback can also require additional effort.

Academic Grade Processor automates these processes by accepting student information and scores, processing the results, calculating GPA, ranking students, and generating short study suggestions.

Features

* Accepts student details
* Accepts course scores
* Validates scores between 0 and 100
* Calculates average scores
* Assigns grades
* Calculates GPA using the Nigerian 5.0 grading standard
* Stores student records in CSV format
* Uses Pandas for data processing
* Ranks students based on GPA and average score
* Allows existing student records to be updated
* Generates AI-powered study suggestions
* Limits AI feedback to 20 words or fewer

Technologies Used

* Python
* Pandas
* OpenAI API
* CSV
* GitHub

## Nigerian 5.0 Grading Scale

| Score    | Grade | Grade Point |
| -------- | ----- | ----------: |
| 70 - 100 | A     |         5.0 |
| 60 - 69  | B     |         4.0 |
| 50 - 59  | C     |         3.0 |
| 45 - 49  | D     |         2.0 |
| 40 - 44  | E     |         1.0 |
| 0 - 39   | F     |         0.0 |

## Project Structure

```text
FIP_Academic_Grade_Processor/
│
├── main.py
├── grade_processor.py
├── data_processor.py
├── ai_feedback.py
├── requirements.txt
├── README.md
│
├── data/
│   └── students.csv
│
└── screenshots/
    ├── add_student.png
    ├── result_report.png
    ├── ranking.png
    ├──CSV Sample.png
    └── update_student.png

```

How the System Works

The system follows this process:

```text
Student Details
       ↓
Course Scores
       ↓
Score Validation
       ↓
Average Score
       ↓
Grade Calculation
       ↓
GPA Calculation
       ↓
Save Student Record
       ↓
Student Ranking
       ↓
AI Study Feedback
```

The application uses a command-line interface where users can add students, view results, rank students, and update existing records.

Data Handling

Student records are stored in:

```text
data/students.csv
```

The system uses Pandas to read, process, sort, and update student academic records.

Each record contains:

* Student ID
* Student Name
* Average Score
* Grade
* GPA

The ranking system sorts students by GPA in descending order. Average score is used as an additional ranking criterion.

Core Logic

Average Score

The system calculates the average of the scores entered for a student's courses.

Grade Calculation

The calculated average is compared with the Nigerian grading scale to determine the student's grade.

GPA Calculation

The student's grade is converted into a grade point using the 5.0 grading standard.

Ranking System

Students are ranked from highest to lowest according to their GPA. Average score is also considered when ranking students.

Student Record Update

Users can select an existing student from the available student list and update the student's name or scores.

When scores are updated, the system automatically recalculates:

* Average Score
* Grade
* GPA

AI Feedback

The OpenAI API generates a short study suggestion based on the student's GPA and grade.

The generated feedback is restricted to 20 words or fewer.

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

Navigate to the project folder:

```bash
cd FIP_Academic_Grade_Processor
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## OpenAI API Configuration

The AI feedback feature requires an OpenAI API key.

Set the API key as an environment variable instead of placing it directly inside the source code.

### Windows Command Prompt

```cmd
set OPENAI_API_KEY=YOUR_API_KEY
```

Then run the application:

```bash
python main.py
```

**Never upload your API key to GitHub.**

## Running the Application

Run:

```bash
python main.py
```

The application provides the following menu:

```text
==============================
Academic Grade Processor
==============================

1. Add Student
2. View Results
3. View Ranking
4. Update Student
5. Exit
```

## Sample Output

```text
==============================
Academic Grade Report
==============================

Student ID: ST001
Name: Mary Johnson
Average Score: 75.00
Grade: A
GPA: 5.0/5.0

AI Feedback:
Excellent performance. Continue maintaining your study habits.
```

## Sample Ranking

```text
==============================
Student Ranking
==============================

1. Mary Johnson - GPA: 5.00/5.0 - Average: 75.00
2. John David - GPA: 4.00/5.0 - Average: 65.00
3. Peter Ali - GPA: 3.00/5.0 - Average: 55.00
```

Key Functions

| Function              | Purpose                                    |
| --------------------- | ------------------------------------------ |
| `calculate_average()` | Calculates the average score               |
| `calculate_grade()`   | Determines the student's grade             |
| `calculate_gpa()`     | Calculates GPA using the 5.0 scale         |
| `save_student()`      | Saves student records                      |
| `rank_students()`     | Ranks students by academic performance     |
| `update_student()`    | Updates an existing student record         |
| `generate_feedback()` | Generates AI study feedback                |
| `add_student()`       | Collects and processes student information |

## Results

The system successfully:

* Accepts student information and scores
* Processes academic scores
* Calculates grades
* Calculates GPA using the Nigerian 5.0 standard
* Stores student records
* Ranks students
* Updates student scores and academic results
* Generates AI-powered study suggestions

## Presentation

Presentation PDF:

**[View Academic Grade Processor Presentation](https://eu.wps.com/cms/docs/d/cbRadbHkCwSldkLe?sa=601.1074)**
