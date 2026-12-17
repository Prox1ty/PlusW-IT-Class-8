import os
import time

import psycopg2
from flask import Flask, jsonify, render_template

app = Flask(__name__)


def get_conn():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        connect_timeout=3,
    )


def record_visit():
    conn = get_conn()
    try:
        cur = conn.cursor()
        cur.execute("CREATE TABLE IF NOT EXISTS visits (id SERIAL PRIMARY KEY)")
        cur.execute("INSERT INTO visits DEFAULT VALUES")
        cur.execute("SELECT COUNT(*) FROM visits")
        count = cur.fetchone()[0]
        conn.commit()
        return count
    finally:
        conn.close()


def check_health():
    """Check the database without recording a visit."""
    start = time.perf_counter()
    try:
        conn = get_conn()
        try:
            conn.cursor().execute("SELECT 1")
        finally:
            conn.close()
    except psycopg2.Error:
        app.logger.exception("Database health check failed")
        return {"healthy": False, "web": "up", "database": "down", "latency_ms": None}
    latency = round((time.perf_counter() - start) * 1000, 1)
    return {"healthy": True, "web": "up", "database": "up", "latency_ms": latency}


@app.route("/")
def home():
    health = check_health()
    count = None
    if health["healthy"]:
        try:
            count = record_visit()
        except psycopg2.Error:
            app.logger.exception("Could not record visit")
            health = {"healthy": False, "web": "up", "database": "down", "latency_ms": None}
    # 503 lets the Jenkins "Check app" stage fail when the database is down
    status = 200 if health["healthy"] else 503
    return render_template("index.html", count=count, health=health), status


@app.route("/health")
def health():
    result = check_health()
    return jsonify(result), 200 if result["healthy"] else 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
