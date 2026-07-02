# Czarina's Restaurant

Website for Czarina's — modern Filipino dining in Marikina City. Flask +
Bootstrap 5 + SQLite, with online reservations, a contact form, and a
staff dashboard.

## Quick start

```bash
venv\Scripts\activate          # Windows
pip install -r requirements.txt
flask db upgrade               # create/upgrade the database
python run.py                  # http://127.0.0.1:5000
```

Local secrets live in `.env` (gitignored). It holds `SECRET_KEY` and
`ADMIN_PASSWORD`; regenerate values with `python -c "import secrets; print(secrets.token_hex(32))"`.

## Editing content

| What | Where |
|---|---|
| Dishes, prices, descriptions | `app/menu.py` |
| Address, phone, hours, social links | `app/restaurant.py` |
| Dish photos | `app/static/images/<category>/` (WebP, 800px wide) |

The menu page, home-page featured dishes, and structured data all read from
`app/menu.py` — edit once, updated everywhere. Mark a dish `"featured": True`
to show it on the home page.

## Staff tools

- **Dashboard**: `/admin` — upcoming reservations and contact messages.
  Sign in with `ADMIN_PASSWORD`. The page 404s until that variable is set.
- **CLI**: `flask reservations` and `flask messages` print the same data
  in the terminal.
- **Email notifications**: set `MAIL_SERVER`, `MAIL_PORT`, `MAIL_USERNAME`,
  `MAIL_PASSWORD`, and `MAIL_TO` in `.env` to get an email for every new
  reservation and message. Unset = notifications are skipped silently.

## Tests

```bash
python -m pytest
```

Covers every public page, reservation validation rules, the contact flow,
admin authentication, and security headers.

## Deployment (Render)

`render.yaml` is a ready-to-use [Render blueprint](https://render.com/docs/blueprint-spec):
connect the repo in Render, and it provisions the web service with a
persistent disk for SQLite, a generated `SECRET_KEY`, and `APP_ENV=production`
(which makes the app refuse to boot without real secrets). Set
`ADMIN_PASSWORD` in the Render dashboard when prompted.

## Utilities

- `scripts/compress_images.py` — batch-converts photos to 800px WebP.
