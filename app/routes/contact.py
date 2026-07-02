from flask import Blueprint, render_template, redirect, url_for
from app.forms.contact_form import ContactForm
from app.extensions import db
from app.models import Contact
from app.notify import notify_contact

contact_bp = Blueprint("contact", __name__, url_prefix="/contact")


@contact_bp.route("/", methods=["GET", "POST"])
def contact():
    form = ContactForm()

    if form.validate_on_submit():
        new_message = Contact(
            name=form.name.data,
            email=form.email.data,
            subject=form.subject.data,
            message=form.message.data,
        )
        db.session.add(new_message)
        db.session.commit()
        notify_contact(new_message)
        return redirect(url_for("main.contact_success"))

    return render_template("contact.html", form=form)
