# conftest.py
# Ensures pytest can import from the project root and web_app package.

import os

os.environ["COURSE_EVALUATION_TEST_FILE"] = "test/course_evaluations.csv"