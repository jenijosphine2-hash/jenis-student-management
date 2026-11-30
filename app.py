import os
import sqlite3
from datetime import date
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-before-deployment")

# Render provides a persistent disk only when you configure one.
# Set DB_PATH to /var/data/students.db when using a Render persistent disk.
DB_PATH = os.environ.get("DB_PATH", str(Path(__file__).with_name("students.db")))

def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    Path(DB_PATH).parent.mkdir(parents=True, exist_ok=True)
    with db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                phone TEXT,
                email TEXT,
                course TEXT NOT NULL,
                join_date TEXT NOT NULL,
                fee_status TEXT NOT NULL
            )
        """)

@app.route("/")
def index():
    q = request.args.get("q", "").strip()
    with db() as conn:
        students = conn.execute("""
            SELECT * FROM students
            WHERE student_name LIKE ? OR phone LIKE ? OR course LIKE ?
            ORDER BY id DESC
        """, (f"%{q}%", f"%{q}%", f"%{q}%")).fetchall()
        total = conn.execute("SELECT COUNT(*) FROM students").fetchone()[0]
    return render_template("index.html", students=students, q=q, total=total, today=date.today().isoformat())

@app.route("/add", methods=["POST"])
def add():
    name = request.form.get("student_name", "").strip()
    course = request.form.get("course", "").strip()
    join_date = request.form.get("join_date", "").strip()
    if not name or not course or not join_date:
        flash("Student name, course and joining date are required.", "error")
        return redirect(url_for("index"))
    try:
        date.fromisoformat(join_date)
    except ValueError:
        flash("Please enter the date in YYYY-MM-DD format.", "error")
        return redirect(url_for("index"))
    with db() as conn:
        cur = conn.execute("""
            INSERT INTO students (student_name, phone, email, course, join_date, fee_status)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, request.form.get("phone", "").strip(),
              request.form.get("email", "").strip(), course, join_date,
              request.form.get("fee_status", "Pending")))
        student_id = cur.lastrowid
    flash(f"Student registered successfully. Student ID: {student_id}", "success")
    return redirect(url_for("index"))

@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit(student_id):
    with db() as conn:
        student = conn.execute("SELECT * FROM students WHERE id=?", (student_id,)).fetchone()
        if student is None:
            flash("Student record not found.", "error")
            return redirect(url_for("index"))
        if request.method == "POST":
            name = request.form.get("student_name", "").strip()
            course = request.form.get("course", "").strip()
            join_date = request.form.get("join_date", "").strip()
            try:
                date.fromisoformat(join_date)
            except ValueError:
                flash("Please enter the date in YYYY-MM-DD format.", "error")
                return render_template("edit.html", student=request.form, student_id=student_id)
            if not name or not course:
                flash("Student name and course are required.", "error")
                return render_template("edit.html", student=request.form, student_id=student_id)
            conn.execute("""
                UPDATE students SET student_name=?, phone=?, email=?, course=?,
                join_date=?, fee_status=? WHERE id=?
            """, (name, request.form.get("phone", "").strip(),
                  request.form.get("email", "").strip(), course, join_date,
                  request.form.get("fee_status", "Pending"), student_id))
            flash("Student record updated.", "success")
            return redirect(url_for("index"))
    return render_template("edit.html", student=student, student_id=student_id)

@app.route("/delete/<int:student_id>", methods=["POST"])
def delete(student_id):
    with db() as conn:
        conn.execute("DELETE FROM students WHERE id=?", (student_id,))
    flash("Student record deleted.", "success")
    return redirect(url_for("index"))

@app.route("/health")
def health():
    return {"status": "ok"}

init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
