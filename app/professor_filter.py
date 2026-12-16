#Fetch professor data and filter

import os

from pandas import read_csv, DataFrame, notna
from dotenv import load_dotenv
from plotly.express import line

load_dotenv()

#Score format to only two decimal places

def rating_format(score):
    return f"{score:.2f}"

#Calculate average professor data

def calculate_average(df, name):
    total = 0
    position = 0
    count = 0

    for instructor in df["instructor"]:
        if instructor == name and notna(df["rating"].iloc[position]):
            total += df["rating"].iloc[position]
            count += 1

        position += 1

    if count > 0:
        return total / count
    else:
        error = "NA"
        return error

#Read in and clean up professor data from Georgetown course evaluation
def clean_professor_data():
    test_file = os.getenv("COURSE_EVALUATION_TEST_FILE")
    if test_file:
        df = read_csv(test_file)
    else:
        from app.db import service

        sheet = service.get_sheet("course_evaluations")
        records = sheet.get_all_records()
        df = DataFrame(records)
    df["instOverall"] = df["instOverall"].replace("", None)
    df["courseOverall"] = df["courseOverall"].replace("", None)
    df["instructor"] = df["instructor"].str.strip()
    df["rating"] = df["instOverall"]
    df["Year, Semester"] = df["year"].astype(str) + " " + df["semester"]
    sem_time = df["Year, Semester"].unique().tolist()
    sem_time.reverse()
    return df, sem_time

#Read in and clean up RMP professor data
def clean_rmp_data():
    df = read_csv("data/rmp_eva_data.csv")

    df["firstName"] = df["firstName"].str.strip()
    df["lastName"] = df["lastName"].str.strip()

    df["instructor"] = df["firstName"] + " " + df["lastName"]
    df["rating"] = df["avgRating"]

    # Exclude profiles with no ratings:
    df = df[df["numRatings"] > 0]

    return df

#Function to create a list of averages of a particular professor distinguished by year and semester - Georgetown data from course evaluation

def per_sem_average(df, name, time):

    average_by_sem = []

    for t in time:

        total = 0
        position = 0
        count = 0

        for instructor in df["instructor"]:
            if instructor == name and df["Year, Semester"].iloc[position] == t:
                if notna(df["rating"].iloc[position]):
                    total += df["rating"].iloc[position]
                    count += 1

            position += 1
        if count > 0:
            average_by_sem.append(total / count)
        else:
            average_by_sem.append(None)

    return average_by_sem

def plot_rating(sem_time, sem_average, title, y_label):
    fig = line(x=sem_time, y=sem_average, title=title, labels={"x": "Year, Semester", "y": y_label}, markers=True)
    return fig

#Run data cleaning functions and calculate average
df, sem_time = clean_professor_data()
rmp_df = clean_rmp_data()

def data_table(sem_time,sem_average):
    per_sem_table = DataFrame({
    "Year, Semester": sem_time,
    "Average Rating": sem_average
    })

    return per_sem_table


if __name__ == "__main__":

    # User name get

    name = input("Please enter your professor's full name in the following format: First Name, Last Name").strip()

    #Calculate File Average from Both Files

    gt_average = calculate_average(df, name)
    rmp_average = calculate_average(rmp_df, name)
    sem_average = per_sem_average(df, name, sem_time)

    #Show data as table

    semester_table = data_table(sem_time, sem_average)

    #Plot data

    chart = plot_rating(sem_time, sem_average, "Professor Rating Over Semesters", "Overall Instructor Rating")
