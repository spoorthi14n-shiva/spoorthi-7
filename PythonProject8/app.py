from flask import Flask
from waitress import serve

app = Flask(__name__)


@app.route('/')
def home():
    return "The server is officially alive!"


if __name__ == "__main__":
    # This print statement just tells YOU it's starting
    print("Server starting on http://127.0.0.1:8080")

    # This line is the engine that KEEP it running
    serve(app, host='127.0.0.1', port=8080)
