from flask import Flask, render_template, request

# from services.(name of the)service import (function name)
from services.reverse_string import reverse_string

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/the-app", methods=["GET", "POST"])
def the_app():
    reversed_word = ""

    if request.method == "POST":
        print("POST received", flush=True)
        word = str(request.form["word"])

        reversed_word = reverse_string(word)
        print(reversed_word, flush=True)

    return render_template("the-app.html", reversed_word=reversed_word)


@app.route("/the-code")
def the_code():
    return render_template("the-code.html")


@app.route("/the-repo")
def the_repo():
    return render_template("https://github.com/gelsonh/reverse-string")


if __name__ == "__main__":
    app.run(debug=True)
