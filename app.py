from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# -------------------------------
# DATABASE SETUP
# -------------------------------

def init_db():
    conn = sqlite3.connect("bookings.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS bookings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        phone TEXT,
        apartment TEXT,
        start_date TEXT,
        duration INTEGER
    )
    """)

    conn.commit()
    conn.close()

init_db()

# -------------------------------
# HOME ROUTE
# -------------------------------

@app.route("/")
def home():
    return render_template("index.html")

# -------------------------------
# BOOKING API
# -------------------------------

@app.route("/book", methods=["POST"])
def book_apartment():

    data = request.get_json()

    name = data.get("name")
    email = data.get("email")
    phone = data.get("phone")
    apartment = data.get("apartment")
    start_date = data.get("start_date")
    duration = data.get("duration")

    conn = sqlite3.connect("bookings.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO bookings
    (name, email, phone, apartment, start_date, duration)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (name, email, phone, apartment, start_date, duration))

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Booking successful!"
    })

# -------------------------------
# CONTACT API
# -------------------------------

@app.route("/contact", methods=["POST"])
def contact():

    data = request.get_json()

    name = data.get("name")
    email = data.get("email")
    message = data.get("message")

    print("New Contact Message")
    print(name, email, message)

    return jsonify({
        "message": "Message sent successfully!"
    })

# -------------------------------
# RUN SERVER
# -------------------------------

if __name__ == "__main__":
    app.run(debug=True)