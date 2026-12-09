#Fetch professor data and filter

import os

from pandas import read_csv
from dotenv import load_dotenv
import plotly.express as plt
from app.course_eva_filter import calculate_average

load_dotenv()

#Score format to only two decimal places

def rating_format(score):
    return f"{score:.2f}"

def load_professor_data():
    df = read_csv("course_eva_data.csv")