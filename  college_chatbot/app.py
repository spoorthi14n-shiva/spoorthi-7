from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)

def get_college(name):
    conn = sqlite3.connect("colleges.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM colleges WHERE name LIKE ?", ('%' + name + '%',))
    result = cursor.fetchone()

    conn.close()

    if result:
        return {
            "College": result[0],
            "Location": result[1],
            "Courses": result[2],
            "Placement": result[3],
            "Website": result[4]
        }
    else:
        return {"message": "College not found"}

# Route to serve HTML page
@app.route("/")
def home():
    return render_template("index.html")

# API route for college details
@app.route("/chatbot")
def chatbot():
    college = request.args.get("college")
    return jsonify(get_college(college))


if __name__ == "__main__":
    app.run(debug=True)