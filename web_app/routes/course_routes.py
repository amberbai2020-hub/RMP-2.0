# web_app/routes/course_routes.py

from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from app.course_filter import (df, sem_time, calculate_course_average, course_professors, per_sem_course_average, data_table, plot_rating)
from web_app.services import (COURSES, get_course, get_school, search_courses, is_valid_school_email)

course_routes = Blueprint("course_routes", __name__)


@course_routes.route("/school/<school_id>/courses", methods=["GET", "POST"])
def course_search(school_id):
    """Page 3B: Course search and results listing."""
    school = get_school(school_id)
    if not school:
        flash("Please select a school before continuing.", "warning")
        return redirect(url_for("school_routes.index"))

    session["school_id"] = school["school_id"]
    email = session.get("user_email")

    if not email or not is_valid_school_email(email, school_id=school_id):
        session["next_url"] = request.full_path
        flash("Please log in with your school account to view ratings.", "warning")
        return redirect(url_for("auth_routes.login"))

    if request.method == "POST":
        query = request.form.get("q", "").strip()
        if not query:
            flash("Please enter a professor name or course title.", "warning")
            return redirect(url_for("course_routes.course_search", school_id=school["school_id"]))
        return redirect(
            url_for("course_routes.course_search", school_id=school["school_id"], q=query)
        )

    raw_query = request.args.get("q")
    if raw_query is not None:
        query = raw_query.strip()
        if not query:
            flash("Please enter a professor name or course title.", "warning")
            results = []
            searched = False
        else:
            # TODO: Integrate course search from app-body branch
            results = search_courses(school["school_id"], query)
            searched = True
            if not results:
                flash("No matching results found.", "info")
    else:
        query = ""
        searched = False

        results = []

        for course in COURSES:
            if course["school_id"] == school["school_id"]:
                results.append(course)

    return render_template(
        "courses.html",
        school=school,
        query=query,
        results=results,
        searched=searched,
    )


@course_routes.route("/school/<school_id>/courses/<course_id>")
def course_detail(school_id, course_id):
    """Page 4B: Course ratings, instructors, and student reviews."""
    school = get_school(school_id)
    if not school:
        flash("Please select a school before continuing.", "warning")
        return redirect(url_for("school_routes.index"))

    session["school_id"] = school["school_id"]
    email = session.get("user_email")

    if not email or not is_valid_school_email(email, school_id=school_id):
        session["next_url"] = request.full_path
        flash("Please log in with your school account to view ratings.", "warning")
        return redirect(url_for("auth_routes.login"))

    course = get_course(school["school_id"], course_id)
    if not course:
        flash("No matching results found.", "info")
        return redirect(
            url_for("course_routes.course_search", school_id=school["school_id"])
        )

    # Assumes get_course() returns the code under "course_code", e.g. ACCT1101.
    course_code = course["course_code"]

    average = calculate_course_average(df, course_code)
    professors = course_professors(df, course_code)
    sem_average = per_sem_course_average(df, course_code, sem_time)

    semester_table = data_table(sem_time, sem_average)
    chart = plot_rating(
        sem_time,
        sem_average,
        "Course Rating Over Semesters",
        "Overall Course Rating"
    )

    return render_template(
        "course_detail.html", school=school, course=course, average_rating=average, professors=professors, semester_rows=semester_table.to_dict("records"), chart_html=chart.to_html(full_html=False))
