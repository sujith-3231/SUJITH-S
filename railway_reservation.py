
# Railway Reservation System

reservations = []
available_seats = 10

while True:
    print("\n===== RAILWAY RESERVATION SYSTEM =====")
    print("1. Book Ticket")
    print("2. View Reservations")
    print("3. Cancel Ticket")
    print("4. Check Available Seats")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        if available_seats > 0:
            name = input("Enter Passenger Name: ")
            age = int(input("Enter Passenger Age: "))
            destination = input("Enter Destination: ")

            ticket = {
                "ticket_id": len(reservations) + 1,
                "name": name,
                "age": age,
                "destination": destination
            }

            reservations.append(ticket)
            available_seats -= 1

            print("Ticket booked successfully!")
            print("Ticket ID:", ticket["ticket_id"])
        else:
            print("Sorry! No seats available.")

    elif choice == "2":
        print("\n===== RESERVATION DETAILS =====")

        if not reservations:
            print("No reservations found.")

        for ticket in reservations:
            print("\nTicket ID:", ticket["ticket_id"])
            print("Passenger:", ticket["name"])
            print("Age:", ticket["age"])
            print("Destination:", ticket["destination"])

    elif choice == "3":
        ticket_id = int(input("Enter Ticket ID to cancel: "))
        found = False

        for ticket in reservations:
            if ticket["ticket_id"] == ticket_id:
                reservations.remove(ticket)
                available_seats += 1
                print("Ticket cancelled successfully!")
                found = True
                break

        if not found:
            print("Ticket not found!")

    elif choice == "4":
        print("Available Seats:", available_seats)

    elif choice == "5":
        print("Thank you for using Railway Reservation System!")
        break

    else:
        print("Invalid choice! Try again.")
