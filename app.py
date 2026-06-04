from flask import Flask, render_template, redirect, url_for
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("team.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        available INTEGER
    )
    """)

    cur.execute("SELECT COUNT(*) FROM users")
    count = cur.fetchone()[0]

    if count == 0:
        users = [
            ("Rahul Sharma - Senior Developer", 1),
            ("Priya Patel - UX Designer", 0),
            ("Arjun Reddy - Project Manager", 1),
            ("Sneha Gupta - QA Engineer", 0),
            ("Vikram Singh - Data Analyst", 1),
            ("Ananya Verma - Frontend Developer", 1)
        ]

        cur.executemany(
            "INSERT INTO users(name, available) VALUES (?, ?)",
            users
        )

    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    conn = sqlite3.connect("team.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM users")
    users = cur.fetchall()

    conn.close()

    return render_template("index.html", users=users)

@app.route("/toggle/<int:user_id>")
def toggle(user_id):
    conn = sqlite3.connect("team.db")
    cur = conn.cursor()

    cur.execute(
        "UPDATE users SET available = NOT available WHERE id=?",
        (user_id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)