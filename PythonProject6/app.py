from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Hello, World!</h1><p>This is my first website running from PyCharm!</p>"

@app.route("/about")
