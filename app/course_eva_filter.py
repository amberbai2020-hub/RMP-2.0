#Fetch professor data and filter

import os

from pandas import read_csv
from dotenv import load_dotenv
import plotly.express as plt

load_dotenv()

#Score format to only two decimal places

def rating_format(score):
    return f"{score:.2f}"

def clean_professor_data():
    df = read_csv("course_eva_data.csv")
    df["instructor"] = df["instructor"].str.strip()

def calculate_average():
    total = 0
    position = 0
    count = 0

    for instructor in df["instructor"]:
        if instructor == name:
            total += df["rating"].iloc[position]
            count += 1

        count += 1

    return total / count

    

if __name__ == "__main__":

    # FETCH THE DATA

    name = input("Please enter your professor's full name (First Name, Last Name): ")

    df = read_csv("course_eva_data.csv")