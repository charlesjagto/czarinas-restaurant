import hmac
import time
from datetime import date
from functools import wraps

from flask import (
    Blueprint, abort, current_app, flash, redirect, render_template,
    request, session, url_for,
)
from flask_wtf import FlaskForm
from wtforms import PasswordField, SubmitField
from wtforms.validators import DataRequired

from app.extensions import db
from app.models import Contact, Reservation

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

# Simple in-memory login throttle: 5 failures locks an IP out for 15 minutes.
# Good enough for a single-process deployment; swap for Flask-Limiter if the
# app ever runs multiple workers.
_MAX_ATTEMPTS = 5
_LOCKOUT_SECONDS = 15 * 60
_failed_logins = {}


class LoginForm(FlaskForm):
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Sign In")


def _is_locked_out(ip):
    attempts, locked_until = _failed_logins.get(ip, (0, 0))
    return attempts >= _MAX_ATTEMPTS and time.time() < locked_until


def _record_failure(ip):
    attempts, _ = _failed_logins.get(ip, (0, 0))
    _failed_logins[ip] = (attempts + 1, time.time() + _LOCKOUT_SECONDS)


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("admin_authenticated"):
            return redirect(url_for("admin.login", next=request.path))
        return view(*args, **kwargs)
    return wrapped


@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    configured_password = current_app.config.get("ADMIN_PASSWORD")
    if not configured_password:
        abort(404)  # admin is invisible until ADMIN_PASSWORD is configured

    if session.get("admin_authenticated"):
        return redirect(url_for("admin.dashboard"))

    form = LoginForm()
    ip = request.remote_addr or "unknown"

    if form.validate_on_submit():
        if _is_locked_out(ip):
            flash("Too many failed attempts. Please try again in 15 minutes.", "danger")
        elif hmac.compare_digest(form.password.data, configured_password):
            _failed_logins.pop(ip, None)
            session["admin_authenticated"] = True
            return redirect(request.args.get("next") or url_for("admin.dashboard"))
        else:
            _record_failure(ip)
            flash("Incorrect password.", "danger")

    return render_template("admin/login.html", form=form)


@admin_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    session.pop("admin_authenticated", None)
    return redirect(url_for("main.index"))


@admin_bp.route("/")
@login_required
def dashboard():
    today = date.today()
    upcoming = (
        Reservation.query.filter(Reservation.date >= today)
        .order_by(Reservation.date, Reservation.time)
        .all()
    )
    past_count = Reservation.query.filter(Reservation.date < today).count()
    messages = Contact.query.order_by(Contact.id.desc()).limit(50).all()
    return render_template(
        "admin/dashboard.html",
        upcoming=upcoming,
        past_count=past_count,
        messages=messages,
        today=today,
    )


@admin_bp.route("/reservations/<int:reservation_id>/delete", methods=["POST"])
@login_required
def delete_reservation(reservation_id):
    reservation = db.session.get(Reservation, reservation_id) or abort(404)
    db.session.delete(reservation)
    db.session.commit()
    flash("Reservation removed.", "success")
    return redirect(url_for("admin.dashboard"))


@admin_bp.route("/messages/<int:message_id>/delete", methods=["POST"])
@login_required
def delete_message(message_id):
    message = db.session.get(Contact, message_id) or abort(404)
    db.session.delete(message)
    db.session.commit()
    flash("Message removed.", "success")
    return redirect(url_for("admin.dashboard"))
