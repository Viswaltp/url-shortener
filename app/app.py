import os
import string
import random
import redis
from flask import Flask, request, jsonify, redirect

app = Flask(__name__)

redis_host = os.getenv("REDIS_HOST", "localhost")
redis_port = int(os.getenv("REDIS_PORT", "6379"))
r = redis.Redis(host=redis_host, port=redis_port, decode_responses=True)


def make_code(length=6):
    chars = string.ascii_letters + string.digits
    return "".join(random.choice(chars) for _ in range(length))


@app.route("/health")
def health():
    try:
        r.ping()
        return jsonify(status="ok"), 200
    except redis.exceptions.ConnectionError:
        return jsonify(status="redis down"), 503


@app.route("/shorten", methods=["POST"])
def shorten():
    data = request.get_json(silent=True) or {}
    url = data.get("url")
    if not url or not url.startswith(("http://", "https://")):
        return jsonify(error="send JSON with a valid url"), 400
    code = make_code()
    r.set(code, url)
    return jsonify(code=code, short_path=f"/{code}"), 201


@app.route("/<code>")
def go(code):
    url = r.get(code)
    if url is None:
        return jsonify(error="not found"), 404
    r.incr(f"hits:{code}")
    return redirect(url, code=302)


@app.route("/stats/<code>")
def stats(code):
    if r.get(code) is None:
        return jsonify(error="not found"), 404
    return jsonify(code=code, hits=int(r.get(f"hits:{code}") or 0))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
