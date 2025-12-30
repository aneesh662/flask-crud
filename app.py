from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Database connection
def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create table
with get_db() as db:
    db.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            position TEXT NOT NULL
        )
    """)

@app.route("/")
def index():
    db = get_db()
    employees = db.execute("SELECT * FROM employees").fetchall()
    return render_template("index.html", employees=employees)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form["name"]
        position = request.form["position"]
        db = get_db()
        db.execute("INSERT INTO employees (name, position) VALUES (?,?)",
                   (name, position))
        db.commit()
        return redirect(url_for("index"))
    return render_template("add.html")

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    db = get_db()
    employee = db.execute("SELECT * FROM employees WHERE id=?", (id,)).fetchone()

    if request.method == "POST":
        name = request.form["name"]
        position = request.form["position"]
        db.execute("UPDATE employees SET name=?, position=? WHERE id=?",
                   (name, position, id))
        db.commit()
        return redirect(url_for("index"))

    return render_template("edit.html", employee=employee)

@app.route("/delete/<int:id>")
def delete(id):
    db = get_db()
    db.execute("DELETE FROM employees WHERE id=?", (id,))
    db.commit()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
