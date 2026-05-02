from flask import Flask, render_template, request, redirect, url_for

from db import create_user, get_current_user

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("pages/index.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        create_user(
            name=request.form.get("name"),
            email=request.form.get("email"),
            password=request.form.get("password"),
        )
        return redirect(url_for("profile"))

    return render_template("pages/register.html")


@app.route("/profile")
def profile():
    user = get_current_user()
    return render_template("pages/profile.html", user=user)


if __name__ == "__main__":
    app.run(debug=True)
