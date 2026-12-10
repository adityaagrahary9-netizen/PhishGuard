
from flask import Flask, render_template, request, jsonify
import sqlite3
from analyzer import analyze_url

app = Flask(__name__)

DATABASE = "phishguard.db"


def initialize_database():
    with sqlite3.connect(DATABASE) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS scans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT NOT NULL,
                hostname TEXT NOT NULL,
                score INTEGER NOT NULL,
                category TEXT NOT NULL,
                findings TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_scan(result):
    findings = "\n".join(result["findings"])

    with sqlite3.connect(DATABASE) as connection:
        connection.execute("""
            INSERT INTO scans
            (url, hostname, score, category, findings)
            VALUES (?, ?, ?, ?, ?)
        """, (
            result["url"],
            result["hostname"],
            result["score"],
            result["category"],
            findings
        ))


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/scan", methods=["POST"])
def scan():
    data = request.get_json(silent=True) or {}
    url = data.get("url", "")

    try:
        result = analyze_url(url)
        save_scan(result)
        return jsonify(result)

    except ValueError as error:
        return jsonify({"error": str(error)}), 400


@app.route("/api/history")
def history():
    with sqlite3.connect(DATABASE) as connection:
        connection.row_factory = sqlite3.Row

        rows = connection.execute("""
            SELECT id, url, hostname, score, category, created_at
            FROM scans
            ORDER BY id DESC
            LIMIT 20
        """).fetchall()

    return jsonify([dict(row) for row in rows])


if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)
