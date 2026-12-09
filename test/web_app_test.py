# test/web_app_test.py

import pytest

from web_app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_choose_school_page(client):
    response = client.get("/")
    assert response.status_code == 200
    html = response.get_data(as_text=True)
    assert "Georgetown University" in html
    assert "Choose your school" in html


def test_choose_school_requires_selection(client):
    response = client.post("/", data={"school_id": ""}, follow_redirects=True)
    assert response.status_code == 200
    assert "Please select a school before continuing." in response.get_data(as_text=True)


def test_choose_school_redirects_to_school_home(client):
    response = client.post("/", data={"school_id": "georgetown"}, follow_redirects=False)
    assert response.status_code == 302
    assert "/school/georgetown" in response.headers["Location"]

    followed = client.get("/school/georgetown")
    assert followed.status_code == 200
    html = followed.get_data(as_text=True)
    assert "Georgetown University" in html
    assert "Find a Professor" in html
    assert "Find a Course" in html
    assert "/school/georgetown/professors" in html
    assert "/school/georgetown/courses" in html


def test_invalid_school_redirects_home(client):
    response = client.get("/school/unknown-u", follow_redirects=True)
    assert response.status_code == 200
    assert "Please select a school before continuing." in response.get_data(as_text=True)


def test_professor_search_and_detail_navigation(client):
    # Empty search shows warning flash
    empty_resp = client.post(
        "/school/georgetown/professors",
        data={"q": "   "},
        follow_redirects=True,
    )
    assert empty_resp.status_code == 200
    assert "Please enter a professor name or course title." in empty_resp.get_data(as_text=True)

    # Matching search returns professor link
    match_resp = client.post(
        "/school/georgetown/professors",
        data={"q": "Erik"},
        follow_redirects=True,
    )
    assert match_resp.status_code == 200
    match_html = match_resp.get_data(as_text=True)
    assert "Erik van Versendaal" in match_html
    assert "/school/georgetown/professors/2040326" in match_html

    # Non-matching search shows info flash
    miss_resp = client.post(
        "/school/georgetown/professors",
        data={"q": "zzzznonexistent"},
        follow_redirects=True,
    )
    assert miss_resp.status_code == 200
    assert "No matching results found." in miss_resp.get_data(as_text=True)

    # Detail page links to courses and review route
    detail_resp = client.get("/school/georgetown/professors/2040326")
    assert detail_resp.status_code == 200
    detail_html = detail_resp.get_data(as_text=True)
    assert "Erik van Versendaal" in detail_html
    assert "Theology" in detail_html
    assert "/school/georgetown/courses/theo-1000" in detail_html
    assert "/review/professor/2040326" in detail_html


def test_course_search_and_detail_navigation(client):
    # Empty search shows warning flash
    empty_resp = client.post(
        "/school/georgetown/courses",
        data={"q": ""},
        follow_redirects=True,
    )
    assert empty_resp.status_code == 200
    assert "Please enter a professor name or course title." in empty_resp.get_data(as_text=True)

    # Matching search returns course link
    match_resp = client.post(
        "/school/georgetown/courses",
        data={"q": "OPAN"},
        follow_redirects=True,
    )
    assert match_resp.status_code == 200
    match_html = match_resp.get_data(as_text=True)
    assert "OPAN 3244" in match_html
    assert "/school/georgetown/courses/opan-3244" in match_html

    # Non-matching search shows info flash
    miss_resp = client.post(
        "/school/georgetown/courses",
        data={"q": "zzzznonexistent"},
        follow_redirects=True,
    )
    assert miss_resp.status_code == 200
    assert "No matching results found." in miss_resp.get_data(as_text=True)

    # Detail page links to instructors and review route
    detail_resp = client.get("/school/georgetown/courses/opan-3244")
    assert detail_resp.status_code == 200
    detail_html = detail_resp.get_data(as_text=True)
    assert "App Development &amp; Web Prototyping" in detail_html
    assert "/school/georgetown/professors/2040326" in detail_html
    assert "/review/course/opan-3244" in detail_html


def test_review_requires_login_and_preserves_destination(client):
    response = client.get("/review/professor/2040326?school_id=georgetown", follow_redirects=False)
    assert response.status_code == 302
    assert "/login" in response.headers["Location"]
    assert "next=" in response.headers["Location"]

    followed = client.get("/review/professor/2040326?school_id=georgetown", follow_redirects=True)
    assert followed.status_code == 200
    html = followed.get_data(as_text=True)
    assert "Please log in before writing a review." in html
    assert "/review/professor/2040326" in html


def test_login_validation_and_stub_behavior(client):
    # Invalid domain email flashes danger
    bad_resp = client.post(
        "/login",
        data={"email": "student@gmail.com"},
        follow_redirects=True,
    )
    assert bad_resp.status_code == 200
    assert "Please enter a valid school email address." in bad_resp.get_data(as_text=True)

    # Valid school email shows integration-pending info without faking auth success
    ok_resp = client.post(
        "/login",
        data={"email": "student@georgetown.edu"},
        follow_redirects=True,
    )
    assert ok_resp.status_code == 200
    html = ok_resp.get_data(as_text=True)
    assert "not yet connected" in html
    with client.session_transaction() as sess:
        assert "user_email" not in sess


def test_authenticated_review_form_and_logout_preserve_school(client):
    client.get("/school/georgetown")
    with client.session_transaction() as sess:
        sess["user_email"] = "student@georgetown.edu"

    form_resp = client.get("/review/course/opan-3244?school_id=georgetown")
    assert form_resp.status_code == 200
    assert "OPAN 3244" in form_resp.get_data(as_text=True)

    # Incomplete submit flashes warning
    bad_submit = client.post(
        "/review/course/opan-3244",
        data={"school_id": "georgetown", "rating": "5", "effort": "", "comment": ""},
        follow_redirects=True,
    )
    assert bad_submit.status_code == 200
    assert "Please complete all required review fields." in bad_submit.get_data(as_text=True)

    # Complete submit hits integration stub without faking success
    stub_submit = client.post(
        "/review/course/opan-3244",
        data={
            "school_id": "georgetown",
            "rating": "5",
            "effort": "3",
            "comment": "Great class!",
        },
        follow_redirects=True,
    )
    assert stub_submit.status_code == 200
    assert "awaiting App-Body backend integration" in stub_submit.get_data(as_text=True)

    # Logout clears user_email while keeping school_id
    logout_resp = client.get("/logout", follow_redirects=True)
    assert logout_resp.status_code == 200
    assert "You have been logged out." in logout_resp.get_data(as_text=True)
    with client.session_transaction() as sess:
        assert "user_email" not in sess
        assert sess.get("school_id") == "georgetown"
