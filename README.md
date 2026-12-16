# RMP 2.0 (Campus Ratings)

A Flask web application for **Campus Ratings (RMP 2.0)** built around a Georgetown University pilot.

Live application: https://rmp-2-0.onrender.com/

The `app` branch provides the web application infrastructure (Flask setup, routing, Jinja templates, Bootstrap 5 layout, flash messaging, and navigation shell) designed to integrate cleanly with core search, authentication, and rating features from the `App-Body` branch. All branches have been merged and integrated into the main branch already in the current version.

## Setup

1. Clone the repository, making sure you clone the main branch and navigate to it locally:

```sh
git clone https://github.com/amberbai2020-hub/RMP-2.0.git
cd RMP-2.0/ 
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

## Google Set Up

Note: The following set up is necessary for user log-in as well as Google Sheet data access. If your modified version data isn't confidential (has public access) or if you are using a local csv data and do not need log in features, tyou can omit this setup after modifying the data-loading and authentication code.

1. Navigate to https://console.cloud.google.com/ and create a Google Cloud project and a Web application OAuth client
2. Folow this navigation order: APIs and services -> Credentials -> Create credentials -> OAuth client ID -> Web application. If prompted, configure the OAuth consent screen. If Google requires test users while the app is in Testing mode, add the accounts that will test login.
3. Add http://localhost:5001/auth/google/callback to the Authorised redirect URIs
4. Copy the client ID and client secret for the .env file below.
5. Return to API, navigate to library and enable Google Sheets and Google Drive APIs
6. Through the side bar, navigate to IAM and Admin -> Service Accounts and create a servie account
7. Click the service account, then navigate to Keys -> Add key -> Create new key -> JSON.
8. Download the key, rename it google-credentials.json, and place it in the project’s main folder. 
9. Create a Google Sheet using evaluation data you have permission to use. To use the existing code without modification, the sheet must contain the following:
- Name the tab course_evaluations
- Keep the required column names (`year`, `semester`, `course`, `course_name`, `instructor`,
`instOverall`, and `courseOverall`)
- Use numeric ratings and years
- Course values should include their section, for example `ACCT1101-01`. If column name or data differs, the corresponding code in the app folder must be modified too.

- If your dataset uses different column names or structure, update the corresponding data-processing functions.

10. Share the Google Sheet with the service account’s email address in view-only mode.
11. Copy the spreadsheet ID from its URL. This is the part between /d/ and /edit.
12. Create a file named .env in the project’s main folder and add:
```env
    GOOGLE_CLIENT_ID="your-client-id"
    GOOGLE_CLIENT_SECRET="your-client-secret"
    SECRET_KEY="your-generated-secret"
    GOOGLE_SHEETS_DOCUMENT_ID="your-spreadsheet-id"
```
13. Generate a secret key by running this command in your terminal, then copy the result into SECRET_KEY
```sh
python -c "import secrets; print(secrets.token_hex(32))"
```
14. Add .env and google-credentials.json to .gitignore. Do not upload these files or confidential evaluation data to GitHub.

## Usage

After completing the environment-variable and Google Sheets setup, start the local website:

```sh

FLASK_APP=web_app python -m flask run --debug --port 5001

```

Open http://localhost:5001 in your browser.

A verified Georgetown Google account is required to access professor and course pages.

Alternative to check the functionality of the code is to run the following commands on your terminal:

```sh 

python -m app.course_filter

#AND

python -m app.professor_filter

```

This will allow you to check out a course code and calculate the results, but not visually examine the results or the graph.

## Running Tests

Run the automated test:

```sh
pytest
```

For confidentiality, the tests use fictional course-evaluation data instead of the private Google Sheet.

## Routes & Integration Points

- `/` — Choose your school (Georgetown University pilot)
- `/school/<school_id>` — School homepage (`Find a Professor`, `Find a Course`)
- `/school/<school_id>/professors` — Professor search and results
- `/school/<school_id>/professors/<professor_id>` — Professor ratings, courses taught
- `/school/<school_id>/courses` — Course search and results
- `/school/<school_id>/courses/<course_id>` — Course ratings, instructors
- `/login` and `/logout` — School email verification UI and session handling
- `/review/<review_type>/<item_id>` — Write a review (requires login; preserves intended destination)

Official course-evaluation data is loaded from a private Google Sheet, and RMP data is loaded from `data/rmp_eva_data.csv`.
Search and lookup functions are defined in `web_app/services.py`.
Review submission is currently a placeholder for future development functions and potential.

## External Resources & Attribution

- Web application structure and patterns follow the `my-first-app-fall-2026` reference project (`web_app/` factory, Blueprints, Jinja inheritance, Bootstrap alerts, `pytest` setup).
- UI built with [Bootstrap 5.3](https://getbootstrap.com/docs/5.3/) and [Bootstrap Icons](https://icons.getbootstrap.com/).
- Routing, message flashing, and template inheritance follow the [Flask documentation](https://flask.palletsprojects.com/) and [Jinja documentation](https://jinja.palletsprojects.com/).
- Google OAuth and Google Sheets integration adapted from [Professor Rossetti’s Flask Sheets template](https://github.com/prof-rossetti/flask-sheets-template-2024).

## AI Assistance

An AI coding assistant (Antigravity / Gemini) was used to help scaffold the Flask blueprints, Bootstrap 5 navy-gold-white shared layout, Jinja templates, temporary sample data service stubs, `pytest` test suite, and README documentation on the `app` branch.

ChatGPT was used to clarify coding concepts and guide edits during integration, testing, troubleshooting, and deployment.