import os

import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)


def check_db():
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        return "DATABASE_URL not set"
    try:
        conn = psycopg2.connect(db_url)
        conn.close()
        return "connected"
    except psycopg2.Error as e:
        return f"error: {e}"


@app.route("/")
def index():
    return jsonify({
        "status": "ok",
        "service": "LGD Flask App",
        "database": check_db(),
    })


@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
