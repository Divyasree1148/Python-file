import random

# Available flights
flights = [
    {"id": 101, "from": "Hyderabad", "to": "Delhi", "price": 5000, "seats": 10},
    {"id": 102, "from": "Hyderabad", "to": "Mumbai", "price": 3500, "seats": 15},
    {"id": 103, "from": "Bangalore", "to": "Chennai", "price": 2500, "seats": 20},
    {"id": 104, "from": "Delhi", "to": "Goa", "price": 6000, "seats": 12}
]

bookings = {}


def view_flights():
    print("\nAvailable Flights")
    print("-" * 65)

    for flight in flights:
        print(
            f"Flight ID: {flight['id']} | "
            f"{flight['from']} to {flight['to']} | "
            f"Price: Rs.{flight['price']} | "
            f"Seats: {flight['seats']}"
        )


def search_flights():
    destination = input("Enter destination: ").strip().lower()

    found = False

    for flight in flights:
        if flight["to"].lower() == destination:
            print(f"\nFlight ID: {flight['id']}")
            print(f"From: {flight['from']}")
            print(f"To: {flight['to']}")
            print(f"Price: Rs.{flight['price']}")
            print(f"Available Seats: {flight['seats']}")
            found = True

    if not found:
        print("No flights available for this destination.")


def book_flight():
    view_flights()

    try:
        flight_id = int(input("\nEnter Flight ID: "))
    except ValueError:
        print("Invalid Flight ID.")
        return

    for flight in flights:
        if flight["id"] == flight_id:

            if flight["seats"] <= 0:
                print("Sorry, no seats available.")
                return

            name = input("Enter passenger name: ").strip()

            if not name:
                print("Passenger name cannot be empty.")
                return

            booking_id = random.randint(10000, 99999)

            while booking_id in bookings:
                booking_id = random.randint(10000, 99999)

            bookings[booking_id] = {
                "name": name,
                "flight_id": flight_id,
                "from": flight["from"],
                "to": flight["to"],
                "price": flight["price"]
            }

            flight["seats"] -= 1

            print("\nFlight Booked Successfully!")
            print(f"Booking ID: {booking_id}")
            print(f"Passenger: {name}")
            print(f"Route: {flight['from']} to {flight['to']}")
            print(f"Ticket Price: Rs.{flight['price']}")
            return

    print("Invalid Flight ID.")


def view_booking():
    try:
        booking_id = int(input("Enter Booking ID: "))
    except ValueError:
        print("Invalid Booking ID.")
        return

    if booking_id in bookings:
        booking = bookings[booking_id]

        print("\nBooking Details")
        print("----------------------")
        print(f"Booking ID: {booking_id}")
        print(f"Passenger: {booking['name']}")
        print(f"Flight ID: {booking['flight_id']}")
        print(f"From: {booking['from']}")
        print(f"To: {booking['to']}")
        print(f"Price: Rs.{booking['price']}")
    else:
        print("Booking not found.")


def cancel_booking():
    try:
        booking_id = int(input("Enter Booking ID to cancel: "))
    except ValueError:
        print("Invalid Booking ID.")
        return

    if booking_id in bookings:
        booking = bookings.pop(booking_id)

        for flight in flights:
            if flight["id"] == booking["flight_id"]:
                flight["seats"] += 1
                break

        print("Booking cancelled successfully!")
    else:
        print("Booking not found.")


def main():
    while True:
        print("\n===== FLIGHT BOOKING SYSTEM =====")
        print("1. View Available Flights")
        print("2. Search Flights")
        print("3. Book Flight")
        print("4. View Booking")
        print("5. Cancel Booking")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            view_flights()

        elif choice == "2":
            search_flights()

        elif choice == "3":
            book_flight()

        elif choice == "4":
            view_booking()

        elif choice == "5":
            cancel_booking()

        elif choice == "6":
            print("Thank you for using Flight Booking System!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
