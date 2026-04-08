from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Hello, World!</h1><p>This is my first website running from PyCharm!</p>"

@app.route("/about")
def about():
    return "<h2>About Page</h2><p>This is a simple Flask website.</p>"

if __name__ == "__main__":
    # Run the app on localhost:5000
    app.run(debug=True)
