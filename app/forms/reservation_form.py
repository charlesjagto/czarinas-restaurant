from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, IntegerField, DateField, TimeField, SubmitField
from wtforms.validators import DataRequired, Email, NumberRange, Length

class ReservationForm(FlaskForm):
    name = StringField('Full Name', validators=[DataRequired(), Length(max=100)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=120)])
    phone = StringField('Phone Number', validators=[DataRequired(), Length(max=20)])
    guests = IntegerField('Number of Guests', validators=[DataRequired(), NumberRange(min=1, max=50)])
    date = DateField('Date', validators=[DataRequired()])
    time = TimeField('Time', validators=[DataRequired()])
    note = TextAreaField('Special Requests', validators=[Length(max=500)])
    submit = SubmitField('Submit Reservation')
