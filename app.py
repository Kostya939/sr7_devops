from flask import Flask
import psycopg2
import os

app = Flask(__name__)

def get_db_connection():
    conn = psycopg2.connect(
        host=os.environ.get("DB_HOST"),
        database=os.environ.get("DB_NAME"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD"),
    )
    return conn

@app.route("/")
def hello():
    return "<h1>Hello, DevOps!</h1>"

@app.route("/notes")
def notes():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM notes;")
    rows = cur.fetchall()
    cur.close()
    conn.close()

    return "<br>".join([f"{row[0]} — {row[1]}" for row in rows])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("APP_PORT", 5000)))
