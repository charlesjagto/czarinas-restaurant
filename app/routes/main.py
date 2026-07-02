from datetime import date

from flask import Blueprint, Response, render_template, url_for

from app.menu import get_menu, get_featured

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    return render_template("home.html", featured=get_featured())


@main_bp.route("/about")
def about():
    return render_template("about.html")


@main_bp.route("/menu")
def menu():
    return render_template("menu.html", menu=get_menu())


@main_bp.route("/success")
def success():
    return render_template(
        "success_base.html",
        title="Reservation Confirmed",
        icon="check",
        heading="Reservation Confirmed!",
        message="Thank you for reserving a table with us. We've recorded your "
                "reservation and look forward to serving you soon.",
        primary_button={"href": url_for("main.menu"), "text": "View Menu"},
    )


@main_bp.route("/contact-success")
def contact_success():
    return render_template(
        "success_base.html",
        title="Message Sent",
        icon="envelope",
        heading="Message Sent Successfully!",
        message="Thank you for contacting us. We've received your message and "
                "will get back to you soon.",
        primary_button={"href": url_for("main.menu"), "text": "View Menu"},
    )


@main_bp.route("/sitemap.xml")
def sitemap():
    pages = [
        url_for("main.index", _external=True),
        url_for("main.about", _external=True),
        url_for("main.menu", _external=True),
        url_for("reservation.reservation", _external=True),
        url_for("contact.contact", _external=True),
    ]
    lastmod = date.today().isoformat()
    urls = "".join(
        f"<url><loc>{page}</loc><lastmod>{lastmod}</lastmod></url>" for page in pages
    )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"{urls}</urlset>"
    )
    return Response(xml, mimetype="application/xml")


@main_bp.route("/robots.txt")
def robots():
    lines = [
        "User-agent: *",
        "Allow: /",
        "Disallow: /admin",
        f"Sitemap: {url_for('main.sitemap', _external=True)}",
    ]
    return Response("\n".join(lines), mimetype="text/plain")
