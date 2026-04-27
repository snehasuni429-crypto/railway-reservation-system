# Railway Reservation System

total_seats = 10
available_seats = list(range(1, total_seats + 1))
bookings = {}   # booking_id : details
booking_counter = 1


def check_availability():
    print(f"\nAvailable Seats: {available_seats}")


def book_ticket():
    global booking_counter

    if not available_seats:
        print("\nNo seats available!")
        return

    name = input("Enter your name: ")
    age = input("Enter your age: ")

    seat = available_seats.pop(0)  # assign first available seat
    booking_id = f"B{booking_counter}"
    booking_counter += 1

    bookings[booking_id] = {
        "name": name,
        "age": age,
        "seat": seat
    }

    print(f"\nBooking Successful! Your Booking ID: {booking_id}")
    print(f"Seat Number: {seat}")


def view_ticket():
    booking_id = input("Enter Booking ID: ")

    if booking_id in bookings:
        data = bookings[booking_id]
        print("\n--- Ticket Details ---")
        print(f"Name: {data['name']}")
        print(f"Age: {data['age']}")
        print(f"Seat Number: {data['seat']}")
    else:
        print("\nInvalid Booking ID!")


def cancel_ticket():
    booking_id = input("Enter Booking ID to cancel: ")

    if booking_id in bookings:
        seat = bookings[booking_id]["seat"]
        available_seats.append(seat)
        available_seats.sort()

        del bookings[booking_id]
        print("\nTicket Cancelled Successfully!")
    else:
        print("\nInvalid Booking ID!")


# Main Menu
while True:
    print("\n===== Railway Reservation System =====")
    print("1. Check Availability")
    print("2. Book Ticket")
    print("3. View Ticket")
    print("4. Cancel Ticket")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        check_availability()
    elif choice == "2":
        book_ticket()
    elif choice == "3":
        view_ticket()
    elif choice == "4":
        cancel_ticket()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice! Please try again.")
