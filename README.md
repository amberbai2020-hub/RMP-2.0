# RMP 2.0 (Campus Ratings)

A Flask web application for **Campus Ratings (RMP 2.0)** built around a Georgetown University pilot.

The `app` branch provides the web application infrastructure (Flask setup, routing, Jinja templates, Bootstrap 5 layout, flash messaging, and navigation shell) designed to integrate cleanly with core search, authentication, and rating features from the `App-Body` branch.

## Setup

1. Clone the repository and check out the `app` branch:
#Specific Navigation depends on the location of your file

```sh
git clone https://github.com/amberbai2020-hub/RMP-2.0.git
cd ~/Downloads/RMP-2.0/ 
git checkout app
```

2. Create and activate a Python virtual environment (e.g., via Anaconda):

```sh
conda create -n rmp-env python=3.11
conda activate rmp-env
```

3. Install dependencies:

```sh
pip install -r requirements.txt
```

## Running the Flask App Locally

Run the development server from the project root (`RMP-2.0/`):

```sh
# macOS / Linux
FLASK_APP=web_app flask run

# Or run directly with Python
python -m web_app
```

```bat
:: Windows (Command Prompt)
set FLASK_APP=web_app
flask run
```

Then open `http://127.0.0.1:5000` in your browser.

## Running Tests

Run the automated test suite from the project root:

```sh
pytest
```

## Routes & Integration Points

- `/` — Choose your school (Georgetown University pilot)
- `/school/<school_id>` — School homepage (`Find a Professor`, `Find a Course`)
- `/school/<school_id>/professors` — Professor search and results
- `/school/<school_id>/professors/<professor_id>` — Professor ratings, courses taught, and student reviews
- `/school/<school_id>/courses` — Course search and results
- `/school/<school_id>/courses/<course_id>` — Course ratings, instructors, and student reviews
- `/login` and `/logout` — School email verification UI and session handling
- `/review/<review_type>/<item_id>` — Write a review (requires login; preserves intended destination)

Temporary sample data and integration stubs live in `web_app/services.py` and are marked with `# TODO` comments where `App-Body` search, email verification, and review persistence will connect. Existing dataset (`georgetown_profs.csv`) and data collection script (`data_downloader.py`) are preserved unchanged.

## External Resources & Attribution

- Web application structure and patterns follow the `my-first-app-fall-2026` reference project (`web_app/` factory, Blueprints, Jinja inheritance, Bootstrap alerts, `pytest` setup).
- UI built with [Bootstrap 5.3](https://getbootstrap.com/docs/5.3/) and [Bootstrap Icons](https://icons.getbootstrap.com/).
- Routing, message flashing, and template inheritance follow the [Flask documentation](https://flask.palletsprojects.com/) and [Jinja documentation](https://jinja.palletsprojects.com/).

## AI Assistance

An AI coding assistant (Antigravity / Gemini) was used to help scaffold the Flask blueprints, Bootstrap 5 navy-gold-white shared layout, Jinja templates, temporary sample data service stubs, `pytest` test suite, and README documentation on the `app` branch.
