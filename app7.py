from flask import Flask, jsonify, request

app = Flask(__name__)
tasks = []


@app.route("/tasks", methods=["POST", "GET"])
def handle_tasks():
    if request.method == "POST":
        d = request.get_json(silent=True) or {}
        task = {
            "id": len(tasks) + 1,
            "title": d.get("title", ""),
            "status": d.get("status", "Pending"),
        }
        tasks.append(task)
        return jsonify(task), 201

    status = request.args.get("status")
    if status:
        return jsonify([t for t in tasks if t["status"].lower() == status.lower()])
    return jsonify(tasks)

if __name__ == "__main__":
    app.run(debug=True)