import os
import sqlite3
import string
import random
from urllib.parse import urlparse

from flask import Flask, render_template, request, redirect, url_for, flash, g

app = Flask(__name__)
app.secret_key = "super-secret-key-change-this"
DATABASE = "urls.db"


# -----------------------------
# Database Functions
# -----------------------------
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db


def init_db():
    db = get_db()
    db.execute("""
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            original_url TEXT NOT NULL,
            short_code TEXT NOT NULL UNIQUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            click_count INTEGER DEFAULT 0
        )
    """)
    db.commit()


@app.teardown_appcontext
def close_db(exception):
    db = g.pop("db", None)
    if db is not None:
        db.close()


# -----------------------------
# Utility Functions
# -----------------------------
def is_valid_url(url: str) -> bool:
    try:
        parsed = urlparse(url)
        return parsed.scheme in ("http", "https") and parsed.netloc != ""
    except Exception:
        return False


def generate_short_code(length: int = 6) -> str:
    characters = string.ascii_letters + string.digits
    return "".join(random.choices(characters, k=length))


def get_unique_short_code() -> str:
    db = get_db()
    while True:
        code = generate_short_code()
        existing = db.execute(
            "SELECT id FROM urls WHERE short_code = ?",
            (code,)
        ).fetchone()
        if not existing:
            return code


def normalize_url(url: str) -> str:
    url = url.strip()
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    return url


# -----------------------------
# Routes
# -----------------------------
@app.route("/", methods=["GET", "POST"])
def index():
    init_db()
    shortened_url = None
    original_url = None
    total_links = 0
    total_clicks = 0

    db = get_db()

    stats = db.execute("""
        SELECT 
            COUNT(*) AS total_links,
            COALESCE(SUM(click_count), 0) AS total_clicks
        FROM urls
    """).fetchone()

    total_links = stats["total_links"]
    total_clicks = stats["total_clicks"]

    if request.method == "POST":
        long_url = request.form.get("long_url", "").strip()
        long_url = normalize_url(long_url)

        if not is_valid_url(long_url):
            flash("Please enter a valid URL (example: https://example.com)", "error")
            return render_template(
                "index.html",
                shortened_url=None,
                original_url=None,
                total_links=total_links,
                total_clicks=total_clicks
            )

        # Reuse existing short link if URL already exists
        existing = db.execute(
            "SELECT short_code FROM urls WHERE original_url = ?",
            (long_url,)
        ).fetchone()

        if existing:
            short_code = existing["short_code"]
        else:
            short_code = get_unique_short_code()
            db.execute(
                "INSERT INTO urls (original_url, short_code) VALUES (?, ?)",
                (long_url, short_code)
            )
            db.commit()

        shortened_url = request.host_url + short_code
        original_url = long_url

    recent_links = db.execute("""
        SELECT original_url, short_code, click_count, created_at
        FROM urls
        ORDER BY id DESC
        LIMIT 5
    """).fetchall()

    return render_template(
        "index.html",
        shortened_url=shortened_url,
        original_url=original_url,
        recent_links=recent_links,
        total_links=total_links,
        total_clicks=total_clicks
    )


@app.route("/<short_code>")
def redirect_to_url(short_code):
    db = get_db()
    row = db.execute(
        "SELECT original_url, click_count FROM urls WHERE short_code = ?",
        (short_code,)
    ).fetchone()

    if row:
        db.execute(
            "UPDATE urls SET click_count = click_count + 1 WHERE short_code = ?",
            (short_code,)
        )
        db.commit()
        return redirect(row["original_url"])

    return render_template(
        "error.html",
        message="Sorry, this short URL does not exist."
    ), 404


@app.route("/all")
def all_links():
    db = get_db()
    rows = db.execute("""
        SELECT original_url, short_code, click_count, created_at
        FROM urls
        ORDER BY id DESC
    """).fetchall()

    return render_template("error.html", message=rows, is_list=True)


if __name__ == "__main__":
    with app.app_context():
        init_db()
    app.run(debug=True)