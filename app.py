from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    if request.method == "POST":
        question = request.form.get("question", "")
    return render_template("index.html", question=question)


@app.route("/about")
def about():
    return "<h1>About</h1><p>This app answers college-related questions.</p>"


if __name__ == "__main__":
    app.run(debug=True)