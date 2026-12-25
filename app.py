from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("queue.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            phone TEXT
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def home():
    conn = sqlite3.connect("queue.db")
    patients = conn.execute(
        "SELECT * FROM patients ORDER BY id"
    ).fetchall()
    conn.close()
    return render_template("index.html", patients=patients)

@app.route("/register", methods=["POST"])
def register():
    name = request.form["name"]
    age = request.form["age"]
    phone = request.form["phone"]

    conn = sqlite3.connect("queue.db")
    conn.execute(
        "INSERT INTO patients (name, age, phone) VALUES (?, ?, ?)",
        (name, age, phone)
    )
    conn.commit()
    conn.close()

    return redirect("/")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)