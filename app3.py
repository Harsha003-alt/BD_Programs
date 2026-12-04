from flask import Flask, request, jsonify
import sqlite3
app = Flask(__name__)
def db():
    return sqlite3.connect("students.db")

@app.route('/students', methods=['POST'])
def post():
    data = request.json
    con = db()
    con.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)")
    con.execute("INSERT INTO students (name, age) VALUES (?, ?)",
                (data['name'], data['age']))
    con.commit()
    con.close()
    return jsonify({"message": "Student Added"})

@app.route('/students', methods=['GET'])
def get():
    con = db()
    rows = con.execute("SELECT * FROM students").fetchall()
    con.close()
    return jsonify(rows)

@app.route('/students/<int:id>', methods=['PUT'])
def update(id):
    data = request.json
    con = db()
    con.execute("UPDATE students SET name=?, age=? WHERE id=?",
                (data['name'], data['age'], id))
    con.commit()
    con.close()
    return jsonify({"message": "Student Updated"})

@app.route('/students/<int:id>', methods=['DELETE'])
def delete(id):
    con = db()
    con.execute("DELETE FROM students WHERE id=?", (id,))
    con.commit()
    con.close()
    return jsonify({"message": "Student Deleted"})

if __name__ == '__main__':
    con = db()
    con.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)")
    con.close()
    app.run(debug=True)
