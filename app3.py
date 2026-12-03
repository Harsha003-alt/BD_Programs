from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
DB_NAME = 'students.db'


def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            age INTEGER
        )
    ''')
    conn.commit()
    conn.close()


@app.route('/students', methods=['POST'])
def insert_student():
    data = request.get_json() or {}
    if not data.get('name') or not data.get('email'):
        return jsonify({"error": "name and email are required"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO students (name, email, age) VALUES (?, ?, ?)',
        (data['name'], data['email'], data.get('age', 0))
    )
    conn.commit()
    student_id = cursor.lastrowid
    conn.close()
    return jsonify({"message": "Student created", "id": student_id}), 201


@app.route('/students', methods=['GET'])
def get_students():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, name, email, age FROM students')
    rows = cursor.fetchall()
    conn.close()
    students = [
        {"id": r["id"], "name": r["name"], "email": r["email"], "age": r["age"]}
        for r in rows
    ]
    return jsonify(students)


@app.route('/students/<int:student_id>', methods=['PUT'])
def update_student(student_id):
    data = request.get_json() or {}
    if not data.get('name') or not data.get('email'):
        return jsonify({"error": "name and email are required"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE students SET name = ?, email = ?, age = ? WHERE id = ?',
        (data['name'], data['email'], data.get('age', 0), student_id)
    )
    conn.commit()
    updated = cursor.rowcount
    conn.close()

    if updated == 0:
        return jsonify({"error": "Student not found"}), 404
    return jsonify({"message": "Student updated"})


@app.route('/students/<int:student_id>', methods=['DELETE'])
def delete_student(student_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM students WHERE id = ?', (student_id,))
    conn.commit()
    deleted = cursor.rowcount
    conn.close()

    if deleted == 0:
        return jsonify({"error": "Student not found"}), 404
    return jsonify({"message": "Student deleted"})


if __name__ == '__main__':
    init_db()
    app.run(debug=True)