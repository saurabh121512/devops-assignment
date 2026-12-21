import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def index():
    return jsonify(message=os.getenv("APP_MESSAGE", "Hello from DevOps app"))

@app.get("/health")
def health():
    return jsonify(status="ok")
