"""Methodist hymn book website (Flask + SQLite)."""
import os
import sqlite3

from flask import Flask, abort, g, render_template, request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__)


def db_path():
    return os.environ.get("HYMNBOOK_DB", os.path.join(BASE_DIR, "hymns.db"))


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(db_path())
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_exc):
    db = g.pop("db", None)
    if db is not None:
        db.close()


@app.route("/")
def index():
    query = request.args.get("q", "").strip()
    db = get_db()
    if query:
        like = f"%{query}%"
        hymns = db.execute(
            "SELECT number, title, first_line, author FROM hymns "
            "WHERE CAST(number AS TEXT) = ? OR title LIKE ? OR first_line LIKE ? "
            "OR author LIKE ? OR lyrics LIKE ? ORDER BY number",
            (query, like, like, like, like),
        ).fetchall()
    else:
        hymns = db.execute(
            "SELECT number, title, first_line, author FROM hymns ORDER BY number"
        ).fetchall()
    return render_template("index.html", hymns=hymns, query=query)


@app.route("/hymn/<int:number>")
def hymn(number):
    db = get_db()
    row = db.execute("SELECT * FROM hymns WHERE number = ?", (number,)).fetchone()
    if row is None:
        abort(404)
    prev_row = db.execute(
        "SELECT number FROM hymns WHERE number < ? ORDER BY number DESC LIMIT 1",
        (number,),
    ).fetchone()
    next_row = db.execute(
        "SELECT number FROM hymns WHERE number > ? ORDER BY number LIMIT 1",
        (number,),
    ).fetchone()
    verses = [v.strip() for v in row["lyrics"].split("\n\n") if v.strip()]
    return render_template(
        "hymn.html", hymn=row, verses=verses, prev=prev_row, next=next_row
    )


@app.route("/health")
def health():
    return {"status": "ok"}


@app.errorhandler(404)
def not_found(_err):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
