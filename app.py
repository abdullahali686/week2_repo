from flask import Flask, render_template, request, redirect, url_for


app = Flask(__name__)

@app.route("/profile")
def profile():
    # This renders templates/profile.html
    return render_template("profile.html")

@app.route("/courses")
def courses():
    # This renders templates/courses.html
    return render_template("courses.html")

@app.route("/recommendations")
def recommendations():
    # This renders templates/recommendations.html
    return render_template("recommendations.html")

@app.route("/register")
def register():
    # This renders templates/register.html
    return render_template("register.html")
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


import psycopg2

app = Flask(__name__)

# -----------------------------
# Database connection
# -----------------------------
def get_db_connection():
    conn = psycopg2.connect(
        host="localhost",
        port="5432",
        database="training_db2",
        user="postgres",
        password="6864"
    )
    return conn

# -----------------------------
# Home / List files
# -----------------------------
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("name")
        if name:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("INSERT INTO week2_files (filename) VALUES (%s);", (name,))
            conn.commit()
            cursor.close()
            conn.close()
        return redirect(url_for("home"))

    # Fetch all files
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, filename FROM week2_files;")
    files = [{"id": row[0], "name": row[1]} for row in cursor.fetchall()]
    cursor.close()
    conn.close()

    return render_template("app2.html", users=files)

# -----------------------------
# Edit a file
# -----------------------------
@app.route("/edit/<int:user_id>", methods=["GET", "POST"])
def edit_user(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    if request.method == "POST":
        name = request.form.get("name")
        if name:
            cursor.execute("UPDATE week2_files SET filename=%s WHERE id=%s;", (name, user_id))
            conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for("home"))

    # Fetch single file
    cursor.execute("SELECT id, filename FROM week2_files WHERE id=%s;", (user_id,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    
    if row:
        edit_user = {"id": row[0], "name": row[1]}
        return render_template("app2.html", edit_user=edit_user)
    else:
        return redirect(url_for("home"))

# -----------------------------
# Delete a file
# -----------------------------
@app.route("/delete/<int:user_id>", methods=["POST"])
def delete_user(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE week2_files SET filename=NULL WHERE id=%s;", (user_id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for("home"))

# -----------------------------
# Run Flask
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
