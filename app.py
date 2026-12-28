import os
from flask import Flask, jsonify

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
BUILD_NUMBER = os.getenv("BUILD_NUMBER", "local")
GIT_COMMIT = os.getenv("GIT_COMMIT", "unknown")


@app.route("/")
def home():
    return """
    <h1>Project 4 - ECR CI/CD Pipeline</h1>
    <p>Flask application is running successfully.</p>
    <p>Automated Docker deployment using Jenkins and AWS ECR.</p>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "message": "Application is running"
    })


@app.route("/version")
def version():
    return jsonify({
        "application": "project4-ecr-app",
        "version": APP_VERSION,
        "build_number": BUILD_NUMBER,
        "git_commit": GIT_COMMIT
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
