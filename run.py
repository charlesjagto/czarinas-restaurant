import os

from app import create_app

app = create_app()

if __name__ == "__main__":
    # Debug defaults to on for local development; set FLASK_DEBUG=0 to disable.
    app.run(debug=os.environ.get("FLASK_DEBUG", "1") == "1")
