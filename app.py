from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    email = request.form.get("email")
    password = request.form.get("password")

    if email == "admin@example.com" and password == "1234":
        return redirect(url_for("success", user_email=email))
    else:
        return "Invalid login"


@app.route("/success")
def success():
    email = request.args.get("user_email")
    return render_template("success.html", email=email)


if __name__ == "__main__":
    app.run(debug=True)

    