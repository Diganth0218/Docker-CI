from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return f"Hello Students! Build: {os.getenv('APP_VERSION', 'v1.0')}"

app.run(host="0.0.0.0", port=4000)


