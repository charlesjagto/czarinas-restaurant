from datetime import date

from flask import Blueprint, render_template, redirect, url_for
from app.extensions import db
from app.models import Reservation
from app.forms.reservation_form import ReservationForm, OPENING_TIME, LAST_SEATING
from app.notify import notify_reservation

reservation_bp = Blueprint("reservation", __name__, url_prefix="/reservation")


@reservation_bp.route("/", methods=["GET", "POST"])
def reservation():
    form = ReservationForm()

    if form.validate_on_submit():
        new_reservation = Reservation(
            name=form.name.data,
            email=form.email.data,
            phone=form.phone.data,
            guests=form.guests.data,
            date=form.date.data,
            time=form.time.data,
            message=form.note.data,
        )
        db.session.add(new_reservation)
        db.session.commit()
        notify_reservation(new_reservation)
        return redirect(url_for("main.success"))

    return render_template(
        "reservation.html",
        form=form,
        today=date.today().isoformat(),
        opening=OPENING_TIME.strftime("%H:%M"),
        last_seating=LAST_SEATING.strftime("%H:%M"),
    )
