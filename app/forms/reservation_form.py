from datetime import date, datetime, time

from flask_wtf import FlaskForm
from wtforms import (
    StringField, TextAreaField, IntegerField, DateField, TimeField, SubmitField,
)
from wtforms.validators import DataRequired, Email, NumberRange, Length, Regexp, ValidationError

OPENING_TIME = time(9, 0)
LAST_SEATING = time(21, 0)  # kitchen closes at 10 PM; last seating an hour before


class ReservationForm(FlaskForm):
    name = StringField("Full Name", validators=[DataRequired(), Length(max=100)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=120)])
    phone = StringField(
        "Phone Number",
        validators=[
            DataRequired(),
            Length(max=20),
            Regexp(r"^[0-9+()\-\s]{7,20}$", message="Please enter a valid phone number."),
        ],
    )
    guests = IntegerField(
        "Number of Guests",
        validators=[
            DataRequired(),
            NumberRange(min=1, max=50, message="We can accommodate 1 to 50 guests."),
        ],
    )
    date = DateField("Date", validators=[DataRequired()])
    time = TimeField("Time", validators=[DataRequired()])
    note = TextAreaField("Special Requests", validators=[Length(max=500)])
    submit = SubmitField("Submit Reservation")

    def validate_date(self, field):
        if field.data < date.today():
            raise ValidationError("Please choose today or a future date.")

    def validate_time(self, field):
        if not (OPENING_TIME <= field.data <= LAST_SEATING):
            raise ValidationError("We seat guests between 9:00 AM and 9:00 PM.")
        if self.date.data == date.today() and field.data <= datetime.now().time():
            raise ValidationError("Please choose a time later today.")
