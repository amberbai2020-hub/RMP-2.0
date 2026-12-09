# web_app/routes/school_routes.py

from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from web_app.services import get_school, get_schools

school_routes = Blueprint("school_routes", __name__)


@school_routes.route("/", methods=["GET", "POST"])
def index():
    """Page 1: Choose your school."""
    if request.method == "POST":
        school_id = request.form.get("school_id", "").strip().lower()
        school = get_school(school_id)
        if not school:
            flash("Please select a school before continuing.", "warning")
            return redirect(url_for("school_routes.index"))

        session["school_id"] = school["school_id"]
        return redirect(url_for("school_routes.school_home", school_id=school["school_id"]))

    return render_template("index.html", schools=get_schools())


@school_routes.route("/school/<school_id>")
def school_home(school_id):
    """Page 2: School homepage with Find a Professor and Find a Course options."""
    school = get_school(school_id)
    if not school:
        flash("Please select a school before continuing.", "warning")
        return redirect(url_for("school_routes.index"))

    session["school_id"] = school["school_id"]
    return render_template("school_home.html", school=school)
