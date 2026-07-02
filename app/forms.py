from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, DateField, TimeField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Email, Length, NumberRange


# ==========================
# Reservation Form
# ==========================
class ReservationForm(FlaskForm):
    name = StringField("Full Name", validators=[DataRequired(), Length(min=2, max=100)])
    email = StringField("Email", validators=[DataRequired(), Email()])
    phone = StringField("Phone Number", validators=[DataRequired(), Length(min=7, max=15)])
    date = DateField("Date", validators=[DataRequired()])
    time = TimeField("Time", validators=[DataRequired()])
    guests = IntegerField("Number of Guests", validators=[DataRequired(), NumberRange(min=1, max=50)])
    message = TextAreaField("Special Requests", validators=[Length(max=500)])
    submit = SubmitField("Reserve Now")

# ==========================
# Contact Form
# ==========================
class ContactForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(min=2, max=50)])
    email = StringField("Email", validators=[DataRequired(), Email()])
    subject = StringField("Subject", validators=[DataRequired(), Length(min=2, max=100)])
    message = TextAreaField("Message", validators=[DataRequired(), Length(min=10)])
    submit = SubmitField("Send")
