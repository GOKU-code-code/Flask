from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# MySQL connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Gnath@424",   # <-- put your password
    database="capsulecorp"
)

cursor = db.cursor()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")

        sql = "INSERT INTO users (name, email) VALUES (%s, %s)"
        cursor.execute(sql, (name, email))
        db.commit()

    cursor.execute("SELECT name, email FROM users")
    users = cursor.fetchall()

    return render_template("index.html", users=users)

if __name__ == "__main__":
    app.run(debug=True)
