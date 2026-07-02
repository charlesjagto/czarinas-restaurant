from flask import Blueprint, render_template, url_for

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return render_template('home.html')

@main_bp.route('/about')
def about():
    return render_template('about.html')

@main_bp.route('/menu')
def menu():
    return render_template('menu.html')

# Shared success page for Reservation
@main_bp.route('/success')
def success():
    return render_template(
        'success_base.html',
        title="Reservation Confirmed",
        icon="fa-solid fa-check",
        heading="Reservation Confirmed!",
        message="Thank you for reserving a table with us. We’ve recorded your reservation and look forward to serving you soon.",
        primary_button={"href": url_for('main.menu'), "text": "View Menu"}
    )

# Shared success page for Contact
@main_bp.route('/contact-success')
def contact_success():
    return render_template(
        'success_base.html',
        title="Message Sent",
        icon="fa-solid fa-envelope-circle-check",
        heading="Message Sent Successfully!",
        message="Thank you for contacting us. We’ve received your message and will get back to you soon.",
        primary_button={"href": url_for('main.menu'), "text": "View Menu"}
    )
