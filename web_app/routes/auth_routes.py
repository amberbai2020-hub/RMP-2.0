# web_app/routes/auth_routes.py

from flask import Blueprint, flash, redirect, render_template, request, session, url_for, current_app

from web_app.services import (get_school, is_valid_school_email)

auth_routes = Blueprint("auth_routes", __name__)


def _safe_next_url(target):
    """Allow only internal relative redirect targets."""
    if target and target.startswith("/") and not target.startswith("//"):
        return target
    return None


@auth_routes.route("/login")
def login():
    raw_next = request.args.get("next") or session.get("next_url")
    next_url = _safe_next_url(raw_next)

    if next_url:
        session["next_url"] = next_url

    school_id = session.get("school_id") or "georgetown"
    school = get_school(school_id)

    return render_template(
        "login.html",
        school=school,
        next_url=next_url
    )

@auth_routes.route("/auth/google/login")
def google_login():
    oauth = current_app.config["OAUTH"]
    redirect_uri = url_for("auth_routes.google_oauth_callback", _external=True)
    return oauth.google.authorize_redirect(redirect_uri)

@auth_routes.route("/auth/google/callback")
def google_oauth_callback():
    oauth = current_app.config["OAUTH"]
    token = oauth.google.authorize_access_token()
    user_info = token.get("userinfo")

    if user_info:
        school_id = session.get("school_id") or "georgetown"
        email = user_info["email"].strip().lower()

        if not user_info.get("email_verified"):
            flash("Please use a verified Google email address.", "warning")
            return redirect(url_for("auth_routes.login"))

        if not is_valid_school_email(email, school_id=school_id):
            flash("Please use your school Google account.", "warning")
            return redirect(url_for("auth_routes.login"))

        # Same session storage as the professor's example:
        session["current_user"] = user_info

        # Your existing app checks this value:
        session["user_email"] = email

        destination = _safe_next_url(session.pop("next_url", None))

        if not destination:
            destination = url_for(
                "school_routes.school_home",
                school_id=school_id
            )

        return redirect(destination)

    flash("Google login did not return account information.", "warning")
    return redirect(url_for("auth_routes.login"))


@auth_routes.route("/logout", methods=["GET", "POST"])
def logout():
    """Log out the current user while preserving selected school context."""
    school_id = session.get("school_id")
    was_logged_in = bool(session.pop("user_email", None))
    session.pop("current_user", None)
    session.pop("next_url", None)

    if was_logged_in:
        flash("You have been logged out.", "info")
    else:
        flash("You are not currently logged in.", "info")

    if school_id and get_school(school_id):
        return redirect(url_for("school_routes.school_home", school_id=school_id))
    return redirect(url_for("school_routes.index"))
