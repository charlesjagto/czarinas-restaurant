from flask import Blueprint, render_template, flash, redirect, url_for
from app.extensions import db
from app.models import Reservation
from app.forms.reservation_form import ReservationForm

# Blueprint with URL prefix
reservation_bp = Blueprint('reservation', __name__, url_prefix='/reservation')

@reservation_bp.route('/', methods=['GET', 'POST'])
def reservation():
    form = ReservationForm()

    if form.validate_on_submit():
        new_reservation = Reservation(
            name=form.name.data,
            email=form.email.data,
            phone=form.phone.data,
            guests=form.guests.data,
            date=form.date.data.strftime('%Y-%m-%d'),
            time=form.time.data.strftime('%H:%M'),
            message=form.note.data  # note field maps to DB's message
        )
        db.session.add(new_reservation)
        db.session.commit()

        flash("Your reservation has been successfully submitted!", "success")
        return redirect(url_for('main.success'))

    return render_template('reservation.html', form=form)
