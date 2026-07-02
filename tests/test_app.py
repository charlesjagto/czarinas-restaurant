from datetime import date, timedelta

import pytest

from app import create_app
from app.extensions import db
from app.models import Contact, Reservation
from app.routes.admin import _failed_logins

ADMIN_PASSWORD = "test-admin-pass"


@pytest.fixture()
def app(tmp_path):
    app = create_app({
        "TESTING": True,
        "WTF_CSRF_ENABLED": False,
        # Overridden here (not after create_app) because Flask-SQLAlchemy
        # creates its engine during init_app.
        "SQLALCHEMY_DATABASE_URI": f"sqlite:///{(tmp_path / 'test.db').as_posix()}",
        "ADMIN_PASSWORD": ADMIN_PASSWORD,
    })
    _failed_logins.clear()
    with app.app_context():
        db.create_all()
        yield app


@pytest.fixture()
def client(app):
    return app.test_client()


def _valid_reservation(**overrides):
    data = {
        "name": "Ana Cruz",
        "email": "ana@example.com",
        "phone": "09171234567",
        "guests": "4",
        "date": (date.today() + timedelta(days=3)).isoformat(),
        "time": "19:00",
        "note": "Window table please",
    }
    data.update(overrides)
    return data


# ---------- public pages ----------

@pytest.mark.parametrize("path", ["/", "/about", "/menu", "/reservation/", "/contact/",
                                  "/sitemap.xml", "/robots.txt"])
def test_public_pages_load(client, path):
    assert client.get(path).status_code == 200


def test_unknown_page_renders_custom_404(client):
    response = client.get("/no-such-page")
    assert response.status_code == 404
    assert b"Page Not Found" in response.data


def test_menu_lists_dishes_with_prices(client):
    response = client.get("/menu")
    assert b"Pistachio Kare Kare" in response.data
    assert "₱920".encode() in response.data


def test_security_headers_present(client):
    headers = client.get("/").headers
    assert "Content-Security-Policy" in headers
    assert headers["X-Content-Type-Options"] == "nosniff"


# ---------- reservation flow ----------

def test_reservation_valid_submission(client, app):
    response = client.post("/reservation/", data=_valid_reservation())
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/success")
    with app.app_context():
        assert Reservation.query.count() == 1


def test_reservation_rejects_past_date(client, app):
    data = _valid_reservation(date=(date.today() - timedelta(days=1)).isoformat())
    response = client.post("/reservation/", data=data)
    assert response.status_code == 200
    assert b"future date" in response.data
    with app.app_context():
        assert Reservation.query.count() == 0


def test_reservation_rejects_after_hours(client, app):
    response = client.post("/reservation/", data=_valid_reservation(time="23:30"))
    assert response.status_code == 200
    assert b"between 9:00 AM and 9:00 PM" in response.data
    with app.app_context():
        assert Reservation.query.count() == 0


def test_reservation_shows_inline_errors_and_keeps_input(client):
    response = client.post("/reservation/", data=_valid_reservation(email="not-an-email"))
    assert b"Invalid email address." in response.data
    assert b"Ana Cruz" in response.data  # input preserved


# ---------- contact flow ----------

def test_contact_valid_submission(client, app):
    response = client.post("/contact/", data={
        "name": "Ben", "email": "ben@example.com",
        "subject": "Party", "message": "Do you host birthdays?",
    })
    assert response.status_code == 302
    with app.app_context():
        assert Contact.query.count() == 1


# ---------- admin ----------

def test_admin_requires_login(client):
    response = client.get("/admin/")
    assert response.status_code == 302
    assert "/admin/login" in response.headers["Location"]


def test_admin_login_and_dashboard(client):
    response = client.post("/admin/login", data={"password": ADMIN_PASSWORD},
                           follow_redirects=True)
    assert b"Dashboard" in response.data


def test_admin_rejects_wrong_password(client):
    response = client.post("/admin/login", data={"password": "wrong"})
    assert b"Incorrect password." in response.data
    assert client.get("/admin/").status_code == 302


def test_admin_hidden_when_unconfigured(client, app):
    app.config["ADMIN_PASSWORD"] = None
    assert client.get("/admin/login").status_code == 404
