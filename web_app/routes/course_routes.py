# web_app/routes/course_routes.py

from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from web_app.services import (
    SAMPLE_COURSES,
    get_course,
    get_school,
    search_courses,
)

course_routes = Blueprint("course_routes", __name__)


@course_routes.route("/school/<school_id>/courses", methods=["GET", "POST"])
def course_search(school_id):
    """Page 3B: Course search and results listing."""
    school = get_school(school_id)
    if not school:
        flash("Please select a school before continuing.", "warning")
        return redirect(url_for("school_routes.index"))

    session["school_id"] = school["school_id"]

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
        # Display temporary sample courses so users can explore course pages right away.
        results = [c for c in SAMPLE_COURSES if c["school_id"] == school["school_id"]]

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

    # TODO: Integrate course rating lookup and reviews from app-body branch
    course = get_course(school["school_id"], course_id)
    if not course:
        flash("No matching results found.", "info")
        return redirect(url_for("course_routes.course_search", school_id=school["school_id"]))

    return render_template(
        "course_detail.html",
        school=school,
        course=course,
    )
