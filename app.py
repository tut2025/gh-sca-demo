from flask import Flask
import requests

app = Flask(__name__)

@app.route("/health")
def health():
    return {"status": "ok"}, 200
