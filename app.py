from flask import Flask, render_template, request

app = Flask(__name__)

# Temporary storage for bookings
bookings = []

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/booking", methods=["GET", "POST"])
def booking():
    if request.method == "POST":
        booking_data = {
            "name": request.form.get("name"),
            "service": request.form.get("service"),
            "date": request.form.get("date")
        }

        bookings.append(booking_data)

        return render_template("booking_success.html", booking=booking_data)

    return render_template("booking.html")

@app.route("/admin")
def admin():
    return render_template("admin.html", bookings=bookings)

if __name__ == "__main__":
    app.run(debug=True)
