# web_app/routes/review_routes.py

from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from web_app.services import (
    get_review_target,
    get_school,
    submit_review,
)

review_routes = Blueprint("review_routes", __name__)


@review_routes.route("/review/<review_type>/<item_id>", methods=["GET", "POST"])
def write_review(review_type, item_id):
    """Write a review for a professor or course (requires login)."""
    if review_type not in ("professor", "course"):
        flash("Invalid review target.", "danger")
        return redirect(url_for("school_routes.index"))

    school_id = (
        request.args.get("school_id")
        or request.form.get("school_id")
        or session.get("school_id")
        or "georgetown"
    )
    school = get_school(school_id)
    if not school:
        flash("Please select a school before continuing.", "warning")
        return redirect(url_for("school_routes.index"))

    session["school_id"] = school["school_id"]

    target = get_review_target(review_type, item_id, school_id=school["school_id"])
    if not target:
        flash("Requested item could not be found.", "warning")
        return redirect(url_for("school_routes.school_home", school_id=school["school_id"]))

    if not session.get("user_email"):
        flash("Please log in before writing a review.", "warning")
        intended_url = url_for(
            "review_routes.write_review",
            review_type=review_type,
            item_id=item_id,
            school_id=school["school_id"],
        )
        session["next_url"] = intended_url
        return redirect(url_for("auth_routes.login", next=intended_url))

    form_data = {"rating": "", "effort": "", "comment": ""}

    if request.method == "POST":
        rating = request.form.get("rating", "").strip()
        effort = request.form.get("effort", "").strip()
        comment = request.form.get("comment", "").strip()
        form_data = {"rating": rating, "effort": effort, "comment": comment}

        if not rating or not effort or not comment:
            flash("Please complete all required review fields.", "warning")
            return render_template(
                "review_form.html",
                school=school,
                target=target,
                form_data=form_data,
            )

        # TODO: Integrate review submission, storage, and rating recalculation from app-body branch
        saved, message = submit_review(
            review_type,
            item_id,
            {
                "school_id": school["school_id"],
                "author_email": session.get("user_email"),
                "rating": rating,
                "effort": effort,
                "comment": comment,
            },
        )
        if saved:
            flash(message, "success")
            return redirect(url_for(target["back_endpoint"], **target["back_kwargs"]))

        flash(message, "info")

    return render_template(
        "review_form.html",
        school=school,
        target=target,
        form_data=form_data,
    )
