from flask import Flask,request, jsonify
app=Flask(__name__)
students=[
    {"id": 1, "name": "Alice", "email": "alice@example.com"},
    {"id": 2, "name": "Bob", "email": "bob@example.com"},
    {"id": 3, "name": "Charlie", "email": "charlie@example.com"},
    {"id": 4, "name": "Vivek", "email":"vivek@exaple.com"},
    {"id": 5, "name":"Nani", "emaail":"nani@example.com"}
]
@app.route('/students',methods=['GET'])
def students_list():
    return jsonify(students)
@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):
    for student in students:
        if student['id'] == id:
            return jsonify(student)

    return jsonify({"error": "Student not found"}), 404


if __name__ == '__main__':
    app.run(debug=True)