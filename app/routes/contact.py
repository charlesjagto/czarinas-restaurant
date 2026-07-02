# app/routes/contact.py

from flask import Blueprint, render_template, redirect, url_for, flash
from app.forms.contact_form import ContactForm
from app.extensions import db
from app.models import Contact  # if you store messages in DB

contact_bp = Blueprint('contact', __name__, url_prefix='/contact')

# ============================
# CONTACT FORM ROUTE
# ============================
@contact_bp.route('/', methods=['GET', 'POST'])
def contact():
    form = ContactForm()

    if form.validate_on_submit():
        # Save contact message
        new_message = Contact(
            name=form.name.data,
            email=form.email.data,
            subject=form.subject.data,
            message=form.message.data
        )
        db.session.add(new_message)
        db.session.commit()

        # Redirect to success page
        return redirect(url_for('main.contact_success'))

    elif form.is_submitted() and not form.validate():
        flash("⚠️ Please correct the errors below and try again.", "danger")

    return render_template('contact.html', form=form)
