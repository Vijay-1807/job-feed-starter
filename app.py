"""Tiny HTTP API over jobfeed.feed.search.

Run:
    pip install flask
    python app.py
Then:
    curl "http://localhost:8000/jobs?city=Pune&q=analyst"
"""
from flask import Flask, request, jsonify
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load("data/jobs.json")


@app.get("/jobs")
def jobs():
    city = request.args.get("city")
    q = request.args.get("q")
    fresher_only = request.args.get("fresher_only", "true").lower() not in ("false", "0", "no")
    results = search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
    return jsonify(results)


@app.get("/")
def index():
    return jsonify({"ok": True, "try": "/jobs?city=Pune&q=analyst"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
