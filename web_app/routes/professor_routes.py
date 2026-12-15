# web_app/routes/professor_routes.py

from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from app.professor_filter import rating_format, calculate_average, clean_professor_data, per_sem_average, plot_rating, data_table

from web_app.services import (
    get_professor,
    get_school
)

professor_routes = Blueprint("professor_routes", __name__)

df, sem_time = clean_professor_data()


@professor_routes.route("/school/<school_id>/professors", methods=["GET", "POST"])
def professor_search(school_id):
    """Page 3A: Professor search and results listing."""
    school = get_school(school_id)
    if not school:
        flash("Please select a school before continuing.", "warning")
        return redirect(url_for("school_routes.index"))

    session["school_id"] = school["school_id"]

    if request.method == "POST":
        query = request.form.get("q", "").strip()
        if not query:
            flash("Please enter a professor name or course title.", "warning")
            return redirect(url_for("professor_routes.professor_search", school_id=school["school_id"]))
        return redirect(
            url_for("professor_routes.professor_search", school_id=school["school_id"], q=query)
        )

    raw_query = request.args.get("q")
    if raw_query is not None:
        query = raw_query.strip()
        if not query:
            flash("Please enter a professor name or course title.", "warning")
            results = []
            searched = False
        else:
            # TODO: Integrate professor search from app-body branch
            results = search_professors(school["school_id"], query)
            searched = True
            if not results:
                flash("No matching results found.", "info")
    else:
        query = ""
        searched = False
        # Display temporary sample records so users can explore professor pages right away.
        results = [
            {**prof, "full_name": f"{prof['firstName']} {prof['lastName']}"}
            for prof in SAMPLE_PROFESSORS
            if prof["school_id"] == school["school_id"]
        ]

    return render_template(
        "professors.html",
        school=school,
        query=query,
        results=results,
        searched=searched,
    )


@professor_routes.route("/school/<school_id>/professors/<professor_id>")
def professor_detail(school_id, professor_id):
    """Page 4A: Professor ratings, courses taught, and student reviews."""
    school = get_school(school_id)
    if not school:
        flash("Please select a school before continuing.", "warning")
        return redirect(url_for("school_routes.index"))

    session["school_id"] = school["school_id"]

    # TODO: Integrate professor rating lookup and reviews from app-body branch
    professor = get_professor(school["school_id"], professor_id)
    if not professor:
        flash("No matching results found.", "info")
        return redirect(url_for("professor_routes.professor_search", school_id=school["school_id"]))

    return render_template(
        "professor_detail.html",
        school=school,
        professor=professor,
    )
