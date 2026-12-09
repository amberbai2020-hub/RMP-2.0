#Fetch professor data and filter

import os

from pandas import read_csv, DataFrame
from dotenv import load_dotenv
from plotly.express import line

load_dotenv()

#Score format to only two decimal places

def rating_format(score):
    return f"{score:.2f}"

def calculate_average(df, name):
    total = 0
    position = 0
    count = 0

    for instructor in df["instructor"]:
        if instructor == name:
            total += df["rating"].iloc[position]
            count += 1

        position += 1

    if count > 0:
        return total / count
    else:
        error = "NA"
        return error

def clean_professor_data():
    df = read_csv("data/course_eva_data.csv")
    df["instructor"] = df["instructor"].str.strip()
    df["Year, Semester"] = df["year"].astype(str) + " " + df["semester"]
    sem_time = df["Year, Semester"].unique().to_list()
    sem_time.reverse()
    return df, sem_time

#Function to create a list of averages of a particular professor distinguished by year and semester

def per_sem_average(df, name, time):

    average_by_sem = []

    for t in time:

        total = 0
        position = 0
        count = 0

        for instructor in df["instructor"]:
            if instructor == name and df["Year, Semester"].iloc[position] == t:
                total += df["rating"].iloc[position]
                count += 1

            position += 1
        if count > 0:
            average_by_sem.append(total / count)
        else:
            average_by_sem.append(None)

    return average_by_sem

def plot_rating(sem_time, sem_average):
    fig = line(x = sem_time, y = sem_average,
        title = "Professor Rating Over Semesters",
        labels = {"x": "Year, Semester", "y": "Overall Instructor Rating"})
    return fig

df, sem_time = clean_professor_data()

def data_table(sem_time,sem_average):
    per_sem_table = DataFrame({
    "Year, Semester": sem_time,
    "Average Rating": sem_average
    })

    return per_sem_table


if __name__ == "__main__":

    # User name get

    name = input("Please enter your professor's full name in the following format: First Name, Last Name")

    #Data Cleaning Finished, Read File Average

    average = calculate_average(df, name)
    sem_average = per_sem_average(df, name, sem_time)

    #Show data as table

    semester_table = data_table(sem_time, sem_average)

    #Plot data

    chart = plot_rating(sem_time, sem_average)
