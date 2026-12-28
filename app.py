"""Student Notes Manager: a small Flask + SQLite notes app."""

import os
import sqlite3
from pathlib import Path

from flask import Flask, flash, g, redirect, render_template, request, url_for

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "database.db"

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY", "dev-key-change-before-deployment")
app.config["DATABASE"] = str(DATABASE)


def get_db():
    """Return one SQLite connection for the current request."""
    if "db" not in g:
        g.db = sqlite3.connect(app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_error=None):
    """Close the request's database connection, if one was opened."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Create the notes table if it does not already exist."""
    with sqlite3.connect(app.config["DATABASE"]) as db:
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                subject TEXT NOT NULL,
                description TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        subject = request.form.get("subject", "").strip()
        description = request.form.get("description", "").strip()

        errors = []
        if not title or not subject or not description:
            errors.append("Please complete all three fields before saving.")
        if len(title) > 120:
            errors.append("Keep the title to 120 characters or fewer.")
        if len(subject) > 80:
            errors.append("Keep the subject to 80 characters or fewer.")
        if len(description) > 5000:
            errors.append("Keep the description to 5,000 characters or fewer.")

        if errors:
            for error in errors:
                flash(error, "error")
            return render_template(
                "index.html", title_value=title, subject_value=subject,
                description_value=description
            ), 400

        db = get_db()
        db.execute(
            "INSERT INTO notes (title, subject, description) VALUES (?, ?, ?)",
            (title, subject, description),
        )
        db.commit()
        flash("Your note has been saved.", "success")
        return redirect(url_for("view_notes"))

    return render_template("index.html", title_value="", subject_value="", description_value="")


@app.get("/notes")
def view_notes():
    notes = get_db().execute(
        "SELECT id, title, subject, description, created_at FROM notes ORDER BY id DESC"
    ).fetchall()
    return render_template("notes.html", notes=notes)


@app.post("/notes/<int:note_id>/delete")
def delete_note(note_id):
    db = get_db()
    result = db.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    db.commit()
    if result.rowcount:
        flash("Note deleted.", "success")
    else:
        flash("That note could not be found.", "error")
    return redirect(url_for("view_notes"))


# Create the database and table on first run so setup stays beginner-friendly.
init_db()

if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
