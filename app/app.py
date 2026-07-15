from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route("/")
def home():
    return "Docker Compose Multi-Container Application is Running!"

@app.route("/db")
def database():
    try:
        connection = mysql.connector.connect(
            host="db",
            user="root",
            password="root",
            database="testdb"
        )
        return "Database Connected Successfully!"
    except:
        return "Database Connection Failed!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)