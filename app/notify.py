"""Outgoing email notifications.

Uses plain SMTP from the standard library. If MAIL_SERVER is not configured,
notifications are logged and skipped — the customer-facing flow never breaks
because of mail problems.
"""

import smtplib
from email.message import EmailMessage

from flask import current_app

from app.restaurant import RESTAURANT


def send_notification(subject, body):
    """Send an email to the restaurant. Returns True if sent."""
    config = current_app.config
    server = config.get("MAIL_SERVER")
    if not server:
        current_app.logger.info("Mail not configured; skipped notification: %s", subject)
        return False

    recipient = config.get("MAIL_TO") or RESTAURANT["email"]
    sender = config.get("MAIL_FROM") or config.get("MAIL_USERNAME") or recipient

    message = EmailMessage()
    message["Subject"] = f"[{RESTAURANT['name']}] {subject}"
    message["From"] = sender
    message["To"] = recipient
    message.set_content(body)

    try:
        with smtplib.SMTP(server, config.get("MAIL_PORT", 587), timeout=10) as smtp:
            smtp.starttls()
            username = config.get("MAIL_USERNAME")
            if username:
                smtp.login(username, config.get("MAIL_PASSWORD") or "")
            smtp.send_message(message)
        return True
    except Exception:
        # Never let a mail failure surface to the guest.
        current_app.logger.exception("Failed to send notification: %s", subject)
        return False


def notify_reservation(reservation):
    send_notification(
        f"New reservation — {reservation.date} {reservation.time:%H:%M}",
        f"Name: {reservation.name}\n"
        f"Date: {reservation.date}\n"
        f"Time: {reservation.time:%H:%M}\n"
        f"Guests: {reservation.guests}\n"
        f"Phone: {reservation.phone}\n"
        f"Email: {reservation.email}\n"
        f"Notes: {reservation.message or '—'}\n",
    )


def notify_contact(contact):
    send_notification(
        f"New message — {contact.subject}",
        f"From: {contact.name} <{contact.email}>\n"
        f"Subject: {contact.subject}\n\n"
        f"{contact.message}\n",
    )
