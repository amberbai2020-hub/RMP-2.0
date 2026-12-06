# web_app/routes/auth_routes.py

from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from web_app.services import (
    get_school,
    is_valid_school_email,
    request_email_verification,
)

auth_routes = Blueprint("auth_routes", __name__)


def _safe_next_url(target):
    """Allow only internal relative redirect targets."""
    if target and target.startswith("/") and not target.startswith("//"):
        return target
    return None


@auth_routes.route("/login", methods=["GET", "POST"])
def login():
    """School email verification and login interface."""
    raw_next = request.args.get("next") or request.form.get("next") or session.get("next_url")
    next_url = _safe_next_url(raw_next)
    if next_url:
        session["next_url"] = next_url

    school_id = session.get("school_id") or "georgetown"
    school = get_school(school_id)
    email = ""
    verification_code = ""

    if request.method == "POST":
        email = request.form.get("email", "").strip()
        verification_code = request.form.get("verification_code", "").strip()

        if not is_valid_school_email(email, school_id=school_id):
            flash("Please enter a valid school email address.", "danger")
            return render_template(
                "login.html",
                school=school,
                email=email,
                verification_code=verification_code,
                next_url=next_url,
            )

        # TODO: Integrate school email verification and authentication from app-body branch
        verified, message = request_email_verification(email, school_id=school_id)
        if verified:
            session["user_email"] = email
            destination = session.pop("next_url", None) or url_for(
                "school_routes.school_home", school_id=school_id
            )
            flash(message, "success")
            return redirect(destination)

        flash(message, "info")

    return render_template(
        "login.html",
        school=school,
        email=email,
        verification_code=verification_code,
        next_url=next_url,
    )


@auth_routes.route("/logout", methods=["GET", "POST"])
def logout():
    """Log out the current user while preserving selected school context."""
    school_id = session.get("school_id")
    was_logged_in = bool(session.pop("user_email", None))
    session.pop("next_url", None)

    if was_logged_in:
        flash("You have been logged out.", "info")
    else:
        flash("You are not currently logged in.", "info")

    if school_id and get_school(school_id):
        return redirect(url_for("school_routes.school_home", school_id=school_id))
    return redirect(url_for("school_routes.index"))
