from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>College FAQ Helper</h1><p>Welcome to the college FAQ app.</p>"


@app.route("/about")
def about():
    return "<h1>About</h1><p>This app answers college-related questions.</p>"


if __name__ == "__main__":
    app.run(debug=True)