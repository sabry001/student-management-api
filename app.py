from flask import Flask,jsonify,request
import sqlite3
app = Flask(__name__)
def connect():
    conn = sqlite3.connect('database.db')
    conn.row_factory=sqlite3.Row
    return conn
def create_table():
    conn = connect()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY ,
            name TEXT ,
            grade INTEGER
)""")
    conn.commit()
    conn.close()
@app.route("/students")
def get_students():
    conn=connect()
    students = conn.execute("SELECT * FROM students").fetchall()
    conn.close()
    return jsonify([dict(s)for s in students])
@app.route("/student/<int:id>")
def get_student(id):
    conn=connect()
    student = conn.execute("SELECT * FROM students WHERE id=?",(id,)
    ).fetchone()
    conn.close()
    if student is None:
        return jsonify({"message":"Student not found"}),404
    return jsonify(dict(student))
@app.route("/addstudent",methods=["POST"])
def add_student():
    data = request.get_json()
    name = data["name"]
    grade = data["grade"]
    conn=connect()
    conn.execute( " INSERT INTO students(name,grade) VALUES (?, ?)",(name,grade))
    

    conn.commit()
    conn.close()
    return jsonify({"message":f"Student {name} added"})
@app.route("/student/<int:id>",methods=["PUT"])
def update_student(id):
    data = request.get_json()
    name = data["name"]
    grade = data["grade"]
    conn=connect()
    conn.execute(
        "UPDATE students SET name=?, grade=? WHERE id=?",(name,grade,id)
    )
    conn.commit()
    conn.close()
    return jsonify({"message":f"Student {name} updated"})
@app.route("/student/<int:id>",methods=["DELETE"])
def delete_student(id):
    conn=connect()
    conn.execute("DELETE FROM students WHERE id=?",(id,))
    conn.commit()
    conn.close()
    return jsonify({"message":f"Student with id {id} deleted"})    

if __name__ == "__main__":
    create_table()
    app.run(debug=True)
