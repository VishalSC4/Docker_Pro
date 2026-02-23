from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector
import time

app = Flask(__name__)
CORS(app)

def get_db():
    return mysql.connector.connect(
        host="docker_project_db",
        user="root",
        password="root",
        database="logindb"
    )

# wait for mysql
for i in range(10):
    try:
        con = get_db()
        con.close()
        break
    except:
        time.sleep(3)

@app.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    username = data.get("username")
    password = data.get("password")

    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(100),
            password VARCHAR(100)
        )
    """)

    cur.execute(
        "INSERT INTO users (username, password) VALUES (%s,%s)",
        (username, password)
    )

    conn.commit()

    cur.close()
    conn.close()

    return jsonify({"message":"Login data saved successfully"})

@app.route("/")
def home():
    return "Backend running"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)