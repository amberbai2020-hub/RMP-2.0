# web_app/__init__.py

import os
from dotenv import load_dotenv
from flask import Flask, session
from authlib.integrations.flask_client import OAuth

from web_app.routes.auth_routes import auth_routes
from web_app.routes.course_routes import course_routes
from web_app.routes.professor_routes import professor_routes
from web_app.routes.review_routes import review_routes
from web_app.routes.school_routes import school_routes
from web_app.services import get_school, get_schools

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY", default="super secret")
GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = SECRET_KEY
    oauth = OAuth(app)
    oauth.register(
        name="google",
        server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
        client_kwargs={"scope": "openid email profile"},
        client_id=GOOGLE_CLIENT_ID,
        client_secret=GOOGLE_CLIENT_SECRET,
    )
    app.config["OAUTH"] = oauth

    @app.context_processor
    def inject_navigation_context():
        school_id = session.get("school_id")
        return {
            "all_schools": get_schools(),
            "current_school": get_school(school_id),
            "current_user": session.get("user_email"),
        }

    app.register_blueprint(school_routes)
    app.register_blueprint(professor_routes)
    app.register_blueprint(course_routes)
    app.register_blueprint(auth_routes)
    app.register_blueprint(review_routes)

    @app.after_request
    def prevent_caching(response):
        response.headers["Cache-Control"] = "no-store"
        return response

    return app

if __name__ == "__main__":
    my_app = create_app()
    my_app.run(debug=True)
