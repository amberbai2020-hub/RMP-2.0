from pandas import DataFrame
from app.professor_filter import calculate_average, per_sem_average


def test_calculate_average():
    df = DataFrame({
        "instructor": ["Alex Example", "Alex Example", "Jamie Example"],
        "rating": [4, 2, 5]
    })

    average = calculate_average(df, "Alex Example")

    assert average == 3


def test_missing_rating():
    df = DataFrame({
        "instructor": ["Alex Example", "Alex Example"],
        "rating": [4, None]
    })

    average = calculate_average(df, "Alex Example")

    assert average == 4


def test_professor_not_found():
    df = DataFrame({
        "instructor": ["Alex Example"],
        "rating": [4]
    })

    average = calculate_average(df, "Unknown Professor")

    assert average == "NA"


def test_per_semester_average():
    df = DataFrame({
        "instructor": [
            "Alex Example",
            "Alex Example",
            "Alex Example",
            "Jamie Example"
        ],
        "rating": [4, 2, 5, 1],
        "Year, Semester": [
            "2025 Fall",
            "2025 Fall",
            "2026 Spring",
            "2026 Spring"
        ]
    })

    semesters = ["2025 Fall", "2026 Spring", "2026 Summer"]

    averages = per_sem_average(df, "Alex Example", semesters)

    assert averages == [3, 5, None]