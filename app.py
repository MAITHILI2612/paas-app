from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "PaaS App Running"

@app.route("/user/<name>")
def user(name):
    return f"Hello {name}, this is PaaS!"