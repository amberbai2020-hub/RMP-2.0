# web_app/routes/professor_routes.py

from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from app.professor_filter import (df, rmp_df, sem_time, calculate_average, per_sem_average, data_table, plot_rating)
from web_app.services import (PROFESSORS, get_professor, get_school, search_professors, is_valid_school_email)

professor_routes = Blueprint("professor_routes", __name__)

@professor_routes.route("/school/<school_id>/professors", methods=["GET", "POST"])
def professor_search(school_id):
    """Page 3A: Professor search and results listing."""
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
        results = []

        for prof in PROFESSORS:
            if prof["school_id"] == school["school_id"]:
                results.append(prof)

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
    email = session.get("user_email")

    if not email or not is_valid_school_email(email, school_id=school_id):
        session["next_url"] = request.full_path
        flash("Please log in with your school account to view ratings.", "warning")
        return redirect(url_for("auth_routes.login"))

    professor = get_professor(school["school_id"], professor_id)
    if not professor:
        flash("No matching results found.", "info")
        return redirect(url_for(
            "professor_routes.professor_search",
            school_id=school["school_id"]
        ))

    name = professor["full_name"]

    gt_average = calculate_average(df, name)
    rmp_average = calculate_average(rmp_df, name)

    sem_average = per_sem_average(df, name, sem_time)
    semester_table = data_table(sem_time, sem_average)

    chart = plot_rating(sem_time, sem_average, "Professor Rating Over Semesters", "Overall Instructor Rating")

    return render_template("professor_detail.html", school=school, professor=professor, gt_average=gt_average, 
       rmp_average=rmp_average, semester_rows=semester_table.to_dict("records"), 
       chart_html=chart.to_html(full_html=False))
