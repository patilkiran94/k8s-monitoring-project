import random
import time
from flask import Flask, Response, request
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

REQUESTS = Counter("app_requests_total", "Total HTTP requests",
                   ["method", "endpoint", "status"])
LATENCY = Histogram("app_request_duration_seconds", "Request latency in seconds",
                    ["endpoint"])

@app.before_request
def start_timer():
    request._start = time.time()

@app.after_request
def record_metrics(resp):
    if request.path != "/metrics":
        LATENCY.labels(request.path).observe(time.time() - request._start)
        REQUESTS.labels(request.method, request.path, resp.status_code).inc()
    return resp

@app.route("/")
def home():
    return "Hello from Kubernetes! 🚀\n"

@app.route("/slow")
def slow():
    time.sleep(random.uniform(0.5, 2))
    return "That was slow...\n"

@app.route("/error")
def error():
    return "Something broke\n", 500

@app.route("/healthz")
def health():
    return "ok\n"

@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
