from flask import Flask, render_template, request, redirect, url_for
import uuid

app = Flask(__name__)

flights = [
    {"id": 101, "source": "Hyderabad", "destination": "Delhi", "price": 5000, "seats": 10},
    {"id": 102, "source": "Hyderabad", "destination": "Mumbai", "price": 3500, "seats": 15},
    {"id": 103, "source": "Bangalore", "destination": "Chennai", "price": 2500, "seats": 20},
    {"id": 104, "source": "Delhi", "destination": "Goa", "price": 6000, "seats": 12}
]

bookings = {}


@app.route("/")
def home():
    return render_template("index.html", flights=flights, bookings=bookings)


@app.route("/book/<int:flight_id>", methods=["POST"])
def book(flight_id):
    name = request.form.get("name", "").strip()

    if not name:
        return "Passenger name is required", 400

    for flight in flights:
        if flight["id"] == flight_id:
            if flight["seats"] <= 0:
                return "No seats available", 400

            booking_id = str(uuid.uuid4())[:8]

            bookings[booking_id] = {
                "name": name,
                "flight": flight.copy()
            }

            flight["seats"] -= 1
            return redirect(url_for("home"))

    return "Flight not found", 404


@app.route("/cancel/<booking_id>", methods=["POST"])
def cancel(booking_id):
    if booking_id in bookings:
        booking = bookings.pop(booking_id)

        for flight in flights:
            if flight["id"] == booking["flight"]["id"]:
                flight["seats"] += 1
                break

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
