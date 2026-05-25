from flask import Flask, request
import sqlite3
app = Flask(__name__)
conn= sqlite3.connect("students.db",check_same_thread=False)
cursor=conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT,
               branch TEXT,
               year INTEGER)
""")
conn.commit()
# # Create Flask app
# app = Flask(__name__)
# @app.route('/')
# def hello():
#     return "hello"

# @app.route('/h')
# def home():
#     return {"This is home page"}

@app.route("/user")
def user():
    return{
        "name": "Lishika",
        "branch": "AIML",
        "year": 3
    }

@app.route("/adduser",methods= ["POST"])
def app_user():
    data= request.json
    name = data["name"]
    branch = data["branch"]
    year = data["year"]

    cursor.execute("INSERT INTO students(name, branch, year)VALUES(?,?,?)",(name, branch, year))
    conn.commit()
    return{
        "message": "Student added successfully.",
        
    }
@app.route("/students")
def get_students():

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    return {
        "students": students
    }
@app.route("/updatestudent/<int:id>", methods=["PUT"])
def update_student(id):

    data = request.json

    name = data["name"]
    branch = data["branch"]
    year = data["year"]

    cursor.execute(
        "UPDATE students SET name=?, branch=?, year=? WHERE id=?",
        (name, branch, year, id)
    )

    conn.commit()

    return {
        "message": f"Student {id} updated successfully"
    }
@app.route("/deletestudent/<int:id>", methods=["DELETE"])
def delete_student(id):

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (id,)
    )

    conn.commit()

    return {
        "message": f"Student {id} deleted successfully"
    }

import os

app.run(
    host="0.0.0.0",
    port=int(os.environ.get("PORT", 5000))
)