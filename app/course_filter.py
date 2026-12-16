#Fetch professor data and filter

import os

from pandas import read_csv, notna
from dotenv import load_dotenv
import plotly.express as plt
# Reuse  functions from professor filter code:
from app.professor_filter import (df, sem_time, plot_rating, data_table, rating_format)

df["course_code"] = df["course"].str.split("-").str[0]

load_dotenv()

# Calculate the overall rating for each course:
def calculate_course_average(df, course):
    total = 0
    position = 0
    count = 0

    for course_code in df["course_code"]:
        if course_code == course and notna(df["courseOverall"].iloc[position]):
            total += df["courseOverall"].iloc[position]
            count += 1

        position += 1

    if count > 0:
        return total / count
    else:
        return "NA"

#List professors who have taught the course to display on web page:
def course_professors(df, course):
    professors = []
    position = 0

    for course_code in df["course_code"]:
        if course_code == course:
            name = df["instructor"].iloc[position]

            if name not in professors:
                professors.append(name)

        position += 1

    return professors

#Calculate per semester course average
def per_sem_course_average(df, course, time):
    average_by_sem = []

    for t in time:
        total = 0
        position = 0
        count = 0

        for course_code in df["course_code"]:
            if course_code == course and df["Year, Semester"].iloc[position] == t:
                if notna(df["courseOverall"].iloc[position]):
                    total += df["courseOverall"].iloc[position]
                    count += 1

            position += 1

        if count > 0:
            average_by_sem.append(total / count)
        else:
            average_by_sem.append(None)

    return average_by_sem


if __name__ == "__main__":
    course = input("Please enter your course code, e.g. ACCT1101: ").strip()

    average = calculate_course_average(df, course)
    professors = course_professors(df, course)
    sem_average = per_sem_course_average(df, course, sem_time)

    semester_table = data_table(sem_time, sem_average)
    chart = plot_rating(sem_time, sem_average, "Course Rating Over Semesters", "Overall Course Rating")