# web_app/services.py
"""Temporary sample data and integration stubs for the Campus Ratings web shell.

All functions in this module define the data contract between the web routes/templates
and the core search, authentication, and rating logic being built on the App-Body branch.
"""

import re

SCHOOLS = {
    "georgetown": {
        "school_id": "georgetown",
        "name": "Georgetown University",
        "short_name": "Georgetown",
        "location": "Washington, D.C.",
        "email_domain": "georgetown.edu",
    }
}

# Temporary sample courses used solely to demonstrate navigation and page layout.
# TODO: Integrate course dataset and rating calculations from app-body branch
SAMPLE_COURSES = [
    {
        "course_id": "opan-3244",
        "school_id": "georgetown",
        "code": "OPAN 3244",
        "title": "App Development & Web Prototyping",
        "department": "Operations & Analytics",
        "avg_rating": 4.7,
        "workload": 3.4,
        "num_ratings": 18,
        "instructor_ids": ["2040326", "3066342"],
        "reviews": [
            {
                "author": "Verified Hoya",
                "date": "Fall 2026",
                "instructor_name": "Erik van Versendaal",
                "rating": 5.0,
                "workload": 3.0,
                "comment": "Hands-on Flask and Python projects with clear weekly milestones.",
            },
            {
                "author": "Verified Hoya",
                "date": "Spring 2026",
                "instructor_name": "Mirtha Navarro",
                "rating": 4.4,
                "workload": 3.8,
                "comment": "Great practical coverage of web routing, testing, and Git workflows.",
            },
        ],
    },
    {
        "course_id": "cosc-1010",
        "school_id": "georgetown",
        "code": "COSC 1010",
        "title": "Introduction to Computer Science",
        "department": "Computer Science",
        "avg_rating": 4.2,
        "workload": 3.9,
        "num_ratings": 34,
        "instructor_ids": ["1507568", "1570740"],
        "reviews": [
            {
                "author": "Verified Hoya",
                "date": "Fall 2025",
                "instructor_name": "Jon Decker",
                "rating": 4.5,
                "workload": 3.5,
                "comment": "Structured labs make debugging approachable even without prior coding.",
            },
        ],
    },
    {
        "course_id": "biol-1203",
        "school_id": "georgetown",
        "code": "BIOL 1203",
        "title": "Foundations in Biology I",
        "department": "Biology",
        "avg_rating": 3.6,
        "workload": 4.3,
        "num_ratings": 52,
        "instructor_ids": ["1570740"],
        "reviews": [
            {
                "author": "Verified Hoya",
                "date": "Spring 2026",
                "instructor_name": "Manus Patten",
                "rating": 3.6,
                "workload": 4.3,
                "comment": "Challenging exams, but lecture slides and office hours are very helpful.",
            },
        ],
    },
    {
        "course_id": "theo-1000",
        "school_id": "georgetown",
        "code": "THEO 1000",
        "title": "The Problem of God",
        "department": "Theology",
        "avg_rating": 4.4,
        "workload": 2.6,
        "num_ratings": 27,
        "instructor_ids": ["2040326"],
        "reviews": [
            {
                "author": "Verified Hoya",
                "date": "Fall 2025",
                "instructor_name": "Erik van Versendaal",
                "rating": 4.4,
                "workload": 2.6,
                "comment": "Thought-provoking seminar discussions and manageable reading load.",
            },
        ],
    },
]

# Temporary sample professors aligned with georgetown_profs.csv field names.
# TODO: Integrate georgetown_profs.csv / database loading from app-body branch
SAMPLE_PROFESSORS = [
    {
        "legacyId": "2040326",
        "school_id": "georgetown",
        "firstName": "Erik",
        "lastName": "van Versendaal",
        "department": "Theology",
        "avgRating": 4.1,
        "avgDifficulty": 2.7,
        "numRatings": 21,
        "wouldTakeAgainPercent": 75.0,
        "course_ids": ["theo-1000", "opan-3244"],
        "reviews": [
            {
                "author": "Verified Hoya",
                "date": "Fall 2026",
                "course_code": "THEO 1000",
                "rating": 4.5,
                "difficulty": 2.5,
                "comment": "Engaging lectures and thoughtful feedback on essays.",
            },
            {
                "author": "Verified Hoya",
                "date": "Spring 2026",
                "course_code": "OPAN 3244",
                "rating": 4.0,
                "difficulty": 3.0,
                "comment": "Encourages questions and connects theory to real examples.",
            },
        ],
    },
    {
        "legacyId": "3066342",
        "school_id": "georgetown",
        "firstName": "Mirtha",
        "lastName": "Navarro",
        "department": "Chemistry",
        "avgRating": 3.5,
        "avgDifficulty": 3.7,
        "numRatings": 13,
        "wouldTakeAgainPercent": 71.4,
        "course_ids": ["opan-3244"],
        "reviews": [
            {
                "author": "Verified Hoya",
                "date": "Spring 2026",
                "course_code": "OPAN 3244",
                "rating": 3.8,
                "difficulty": 3.5,
                "comment": "Detailed problem sets that prepare you well for assessments.",
            },
        ],
    },
    {
        "legacyId": "1507568",
        "school_id": "georgetown",
        "firstName": "Jon",
        "lastName": "Decker",
        "department": "English",
        "avgRating": 4.1,
        "avgDifficulty": 1.6,
        "numRatings": 8,
        "wouldTakeAgainPercent": 87.5,
        "course_ids": ["cosc-1010"],
        "reviews": [
            {
                "author": "Verified Hoya",
                "date": "Fall 2025",
                "course_code": "COSC 1010",
                "rating": 4.3,
                "difficulty": 1.8,
                "comment": "Clear grading rubrics and constructive workshop critiques.",
            },
        ],
    },
    {
        "legacyId": "1570740",
        "school_id": "georgetown",
        "firstName": "Manus",
        "lastName": "Patten",
        "department": "Biology",
        "avgRating": 2.9,
        "avgDifficulty": 3.8,
        "numRatings": 121,
        "wouldTakeAgainPercent": 44.9,
        "course_ids": ["biol-1203", "cosc-1010"],
        "reviews": [
            {
                "author": "Verified Hoya",
                "date": "Spring 2026",
                "course_code": "BIOL 1203",
                "rating": 3.0,
                "difficulty": 4.0,
                "comment": "Expect rigorous exams; start reviewing lecture notes early.",
            },
        ],
    },
]


def get_schools():
    """Return the available schools for selection."""
    return list(SCHOOLS.values())


def get_school(school_id):
    """Look up a school by its URL identifier."""
    if not school_id:
        return None
    return SCHOOLS.get(school_id.strip().lower())


def _professor_summary(prof):
    return {
        **prof,
        "full_name": f"{prof['firstName']} {prof['lastName']}",
    }


def search_professors(school_id, query):
    """Return matching professors for a school and search query.

    # TODO: Integrate professor search from app-body branch
    """
    cleaned = (query or "").strip().lower()
    if not cleaned:
        return []

    matches = []
    for prof in SAMPLE_PROFESSORS:
        if prof["school_id"] != school_id:
            continue
        full_name = f"{prof['firstName']} {prof['lastName']}".lower()
        department = prof["department"].lower()
        if cleaned in full_name or cleaned in department:
            matches.append(_professor_summary(prof))
    return matches


def get_professor(school_id, professor_id):
    """Return a single professor record with linked courses and reviews.

    # TODO: Integrate professor rating lookup and reviews from app-body branch
    """
    prof = next(
        (
            p
            for p in SAMPLE_PROFESSORS
            if p["school_id"] == school_id and p["legacyId"] == str(professor_id)
        ),
        None,
    )
    if prof is None:
        return None

    courses_taught = [
        c for c in SAMPLE_COURSES if c["course_id"] in prof.get("course_ids", [])
    ]
    return {
        **_professor_summary(prof),
        "courses_taught": courses_taught,
    }


def search_courses(school_id, query):
    """Return matching courses for a school and search query.

    # TODO: Integrate course search from app-body branch
    """
    cleaned = (query or "").strip().lower()
    if not cleaned:
        return []

    matches = []
    for course in SAMPLE_COURSES:
        if course["school_id"] != school_id:
            continue
        haystack = f"{course['code']} {course['title']} {course['department']}".lower()
        if cleaned in haystack:
            matches.append(course)
    return matches


def get_course(school_id, course_id):
    """Return a single course record with linked instructors and reviews.

    # TODO: Integrate course rating lookup and reviews from app-body branch
    """
    course = next(
        (
            c
            for c in SAMPLE_COURSES
            if c["school_id"] == school_id and c["course_id"] == course_id
        ),
        None,
    )
    if course is None:
        return None

    instructors = [
        _professor_summary(p)
        for p in SAMPLE_PROFESSORS
        if p["legacyId"] in course.get("instructor_ids", [])
    ]
    return {
        **course,
        "instructors": instructors,
    }


def get_review_target(review_type, item_id, school_id="georgetown"):
    """Resolve metadata for a professor or course review target."""
    if review_type == "professor":
        prof = get_professor(school_id, item_id)
        if not prof:
            return None
        return {
            "review_type": "professor",
            "item_id": prof["legacyId"],
            "school_id": school_id,
            "title": prof["full_name"],
            "subtitle": f"{prof['department']} Department",
            "back_endpoint": "professor_routes.professor_detail",
            "back_kwargs": {"school_id": school_id, "professor_id": prof["legacyId"]},
        }

    if review_type == "course":
        course = get_course(school_id, item_id)
        if not course:
            return None
        return {
            "review_type": "course",
            "item_id": course["course_id"],
            "school_id": school_id,
            "title": f"{course['code']}: {course['title']}",
            "subtitle": f"{course['department']} Department",
            "back_endpoint": "course_routes.course_detail",
            "back_kwargs": {"school_id": school_id, "course_id": course["course_id"]},
        }

    return None


def is_valid_school_email(email, school_id="georgetown"):
    """Validate basic school email syntax and institutional domain."""
    cleaned = (email or "").strip().lower()
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", cleaned):
        return False
    school = get_school(school_id)
    expected_domain = school["email_domain"] if school else "georgetown.edu"
    return cleaned.endswith(f"@{expected_domain}")


def request_email_verification(email, school_id="georgetown"):
    """Stub for sending a school email verification code.

    # TODO: Integrate school email verification and authentication from app-body branch
    """
    return (
        False,
        "Email verification is not yet connected. Authentication will be enabled once integrated with the App-Body branch.",
    )


def submit_review(review_type, item_id, review_data):
    """Stub for saving a submitted professor or course review.

    # TODO: Integrate review submission, storage, and rating recalculation from app-body branch
    """
    return (
        False,
        "Review submission is awaiting App-Body backend integration. No review was saved.",
    )
