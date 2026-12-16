# web_app/services.py
from app.course_filter import df, calculate_course_average
from app.professor_filter import rmp_df

import re

COURSES = []
added_codes = []

for row in df.to_dict("records"):
    code = row["course_code"]

    if code not in added_codes:
        COURSES.append({
            "course_id": code,
            "course_code": code,
            "school_id": "georgetown",
            "code": code,
            "title": row["course_name"],
            "department": "",
            "reviews": []
        })

        added_codes.append(code)

PROFESSORS = []

for row in rmp_df.to_dict("records"):
    row["legacyId"] = str(row["legacyId"])
    row["school_id"] = "georgetown"
    row["full_name"] = row["instructor"]
    row["reviews"] = []

    PROFESSORS.append(row)

SCHOOLS = {
    "georgetown": {
        "school_id": "georgetown",
        "name": "Georgetown University",
        "short_name": "Georgetown",
        "location": "Washington, D.C.",
        "email_domain": "georgetown.edu",
    }
}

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
    cleaned = (query or "").strip().lower()

    if not cleaned:
        return []

    matches = []

    for prof in PROFESSORS:
        if prof["school_id"] == school_id:
            full_name = prof["full_name"].lower()
            department = prof["department"].lower()

            if cleaned in full_name or cleaned in department:
                matches.append(prof)

    return matches


def get_professor(school_id, professor_id):
    for prof in PROFESSORS:
        if prof["school_id"] == school_id and prof["legacyId"] == str(professor_id):
            courses_taught = []
            added_codes = []
            position = 0

            for instructor in df["instructor"]:
                if instructor == prof["full_name"]:
                    code = df["course_code"].iloc[position]

                    if code not in added_codes:
                        for course in COURSES:
                            if course["course_code"] == code:
                                courses_taught.append(course)

                        added_codes.append(code)

                position += 1

            prof["courses_taught"] = courses_taught
            return prof

    return None


def search_courses(school_id, query):
    matches = []
    query = query.strip().lower()

    for course in COURSES:
        if course["school_id"] == school_id:
            if query in course["code"].lower() or query in course["title"].lower():
                matches.append(course)

    return matches


def get_course(school_id, course_id):
    for course in COURSES:
        if course["school_id"] == school_id and course["course_id"] == course_id:
            return course

    return None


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
