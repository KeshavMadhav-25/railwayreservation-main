import datetime
from models import users, passenger, train, Ticket
import valid
from valid import (load_json, save_json, generate_pnr, validate_name, validate_age, validate_email, validate_gender, validate_password, validate_phone, validate_seat_no, validate_travel_date)

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin321"


class ReservationSystem:
    def __init__(self):
        self.currentuser = None

    def register_user(self):
        name = validate_name("Enter your name: ")
        age = validate_age("Enter your age: ")
        gender = validate_gender("Enter your gender (Male/Female/Other): ")
        email = validate_email("Enter your email: ")
        user = load_json(valid.user_file)
        if any(h["email"] == email for h in user):
            print("This user already exists")
            return
        phone = validate_phone("Enter your phone number: ")
        password = validate_password("Enter your password: ")
        new_id = (max((g["user_id"] for g in user), default=0)) + 1
        newuser = users(name, new_id, age, gender, phone, email, password)
        user.append(newuser.to_dict())
        save_json(valid.user_file, user)
        print(f"\nRegistration completed, your user_id is {new_id}")

    def login(self):
        email = input("enter your email ").strip().lower()
        password = input("enter your password").strip()
        user = load_json(valid.user_file)
        match = next((p for p in user if p["email"] == email), None)
        if not match:
            print("user not found")
            return False
        if match["password"] != password:
            print("incorrect password")
            return False
        self.currentuser = users.from_dict(match)
        print("login successful")
        print(f"welcome {self.currentuser.user_id} {self.currentuser.name}")
        return True

    def logout(self):
        print("you are logged out")
        self.currentuser = None

    def display_trains_header(self):
        print("===== AVAILABLE TRAINS =====")
        print(f"{'Train No':<10} {'Train Name':<20} {'Source':<15} {'Destination':<15} {'Total Seats':<12} {'Available Seats':<15} {'Fare':<10}")
        print("=" * 90)

    def search_train(self):
        source = input("Enter source station: ").strip()
        destination = input("Enter destination station: ").strip()
        train_data = load_json(valid.train_file)
        matching_trains = [t for t in train_data if t["source"].lower() == source.lower() and t["destination"].lower() == destination.lower()]
        if not matching_trains:
            print("No trains found for the given source and destination.")
            return
        self.display_trains_header()
        for t in matching_trains:
            print(f"{t['train_no']:<10} {t['train_name']:<20} {t['source']:<15} {t['destination']:<15} {t['total_seats']:<12} {t['available_seats']:<15} {t['fare']:<10}")

    def find_train_by_number(self, trains, train_no):
        match = next((t for t in trains if str(t["train_no"]) == str(train_no)), None)
        if not match:
            print("Train not found")
        return match

    def exit(self):
        print("Exiting the system. Goodbye!")

    def book_ticket(self):
        trains = load_json(valid.train_file)
        train_no = input("Enter train number to book ticket: ").strip()
        train_data = self.find_train_by_number(trains, train_no)
        if not train_data:
            return
        Train = train.from_dict(train_data)
        travel_date = validate_travel_date("Enter travel date (YYYY-MM-DD): ")
        try:
            number_of_passengers = int(input("Enter number of passengers: "))
        except ValueError:
            print("Invalid number of passengers.")
            return
        if number_of_passengers < 1:
            print("Number of passengers must be at least 1.")
            return
        if not Train.check_availability(number_of_passengers):
            print("Not enough available seats for the selected train.")
            return
        bookings = load_json(valid.booking_file)
        issued_tickets = []
        base_seat = Train.total_seats - Train.available_seats + 1
        for i in range(1, number_of_passengers + 1):
            print(f"\nEnter details for Passenger {i}:")
            passenger_id = len(bookings) + len(issued_tickets) + 1
            name = validate_name("Enter passenger name: ")
            age = validate_age("Enter passenger age: ")
            gender = validate_gender("Enter passenger gender (Male/Female/Other): ")
            berth_preference = input("Enter berth preference (Lower/Upper/Middle): ").strip().title()
            passenger_obj = passenger(passenger_id, name, age, gender, berth_preference)
            seat_no = base_seat + i - 1
            ticket = Ticket(
                pnr=generate_pnr(),
                train_no=Train.train_no,
                user=self.currentuser.user_id,
                passenger=passenger_obj,
                seat_no=seat_no,
                booking_date=datetime.datetime.now().strftime("%Y-%m-%d"),
                travel_date=travel_date,
                status="Confirmed",
                fare=Train.fare
            )
            bookings.append(ticket.to_dict())
            issued_tickets.append(ticket)
        Train.book_seat(number_of_passengers)
        for idx, t in enumerate(trains):
            if str(t["train_no"]) == str(Train.train_no):
                trains[idx] = Train.to_dict()
                break
        save_json(valid.train_file, trains)
        save_json(valid.booking_file, bookings)
        print("booking successful")
        for ticket in issued_tickets:
            ticket.print_ticket()
            print()

    def cancel_ticket(self):
        pnr = input("Enter PNR number to cancel ticket: ").strip()
        bookings = load_json(valid.booking_file)
        ticket_to_cancel = next((b for b in bookings if b["pnr"] == pnr), None)
        if not ticket_to_cancel:
            print("Ticket not found.")
            return
        if ticket_to_cancel.get("user") != self.currentuser.user_id:
            print("You can only cancel your own tickets.")
            return
        if ticket_to_cancel.get("status") == "Cancelled":
            print("Ticket is already cancelled.")
            return
        ticket_to_cancel["status"] = "Cancelled"
        save_json(valid.booking_file, bookings)
        trains = load_json(valid.train_file)
        train_data = next((t for t in trains if str(t["train_no"]) == str(ticket_to_cancel.get("train_no"))), None)
        if train_data:
            Train = train.from_dict(train_data)
            Train.cancel_seat(1)
            for idx, t in enumerate(trains):
                if str(t["train_no"]) == str(Train.train_no):
                    trains[idx] = Train.to_dict()
                    break
            save_json(valid.train_file, trains)
        print(f"Ticket with PNR {pnr} has been cancelled successfully.")

    def view_bookings(self):
        bookings = load_json(valid.booking_file)
        user_bookings = [b for b in bookings if b.get("user") == self.currentuser.user_id]
        if not user_bookings:
            print("No bookings found for the current user.")
            return
        print("===== YOUR BOOKINGS =====")
        for booking in user_bookings:
            ticket = Ticket.from_dict(booking)
            ticket.print_ticket()
            print()

    def view_profile(self):
        if not self.currentuser:
            print("No user is currently logged in.")
            return
        self.currentuser.view_profile()

    def change_password(self):
        if not self.currentuser:
            print("No user is currently logged in.")
            return
        current_password = input("Enter your current password: ")
        if current_password != self.currentuser.password:
            print("Incorrect current password.")
            return
        new_password = validate_password("Enter your new password: ")
        self.currentuser.password = new_password
        users_data = load_json(valid.user_file)
        for idx, user in enumerate(users_data):
            if user["user_id"] == self.currentuser.user_id:
                users_data[idx] = self.currentuser.to_dict()
                break
        save_json(valid.user_file, users_data)
        print("Password changed successfully.")

    def admin_login(self):
        username = input("Enter admin username: ")
        password = input("Enter admin password: ")
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            print("Admin login successful.")
            return True
        else:
            print("Invalid admin credentials.")
            return False


class AdminPanel:
    def print_train_header(self):
        print("===== TRAIN DETAILS =====")
        print(f"{'Train No':<10} {'Train Name':<20} {'Source':<15} {'Destination':<15} {'Total Seats':<12} {'Available Seats':<15} {'Fare':<10}")
        print("=" * 90)

    def add_train(self):
        trains = load_json(valid.train_file)
        train_no = input("Enter train number: ").strip()
        if any(str(t["train_no"]) == train_no for t in trains):
            print("Train with this number already exists.")
            return
        train_name = input("Enter train name: ").strip()
        train_source = input("Enter source station: ").strip()
        train_destination = input("Enter destination station: ").strip()
        if not train_name or not train_source or not train_destination:
            print("Train name, source, and destination cannot be empty.")
            return
        train_departure_time = input("Enter departure time (HH:MM): ").strip()
        train_arrival_time = input("Enter arrival time (HH:MM): ").strip()
        try:
            train_total_seats = int(input("Enter total seats: "))
            train_fare = float(input("Enter fare: "))
        except ValueError:
            print("Total seats and fare must be numeric.")
            return
        if train_total_seats < 1 or train_fare < 0:
            print("Total seats must be positive and fare cannot be negative.")
            return
        new_train = train(train_no, train_name, train_source, train_destination, train_departure_time, train_arrival_time, train_total_seats, train_total_seats, train_fare)
        trains.append(new_train.to_dict())
        save_json(valid.train_file, trains)
        print("Train added successfully.")

    def delete_train(self):
        trains = load_json(valid.train_file)
        train_no = input("Enter train number to delete: ").strip()
        train_to_delete = next((t for t in trains if str(t["train_no"]) == train_no), None)
        if not train_to_delete:
            print("Train not found.")
            return
        trains.remove(train_to_delete)
        save_json(valid.train_file, trains)
        print(f"Train with number {train_no} has been deleted successfully.")

    def update_train(self):
        trains = load_json(valid.train_file)
        train_no = input("Enter train number to update: ").strip()
        train_to_update = next((t for t in trains if str(t["train_no"]) == train_no), None)
        if not train_to_update:
            print("Train not found.")
            return
        print("Enter new details (leave blank to keep current value):")
        train_to_update['train_name'] = input(f"Enter train name [{train_to_update['train_name']}]: ").strip() or train_to_update['train_name']
        train_to_update['source'] = input(f"Enter source station [{train_to_update['source']}]: ").strip() or train_to_update['source']
        train_to_update['destination'] = input(f"Enter destination station [{train_to_update['destination']}]: ").strip() or train_to_update['destination']
        train_to_update['departure_time'] = input(f"Enter departure time (HH:MM) [{train_to_update['departure_time']}]: ").strip() or train_to_update['departure_time']
        train_to_update['arrival_time'] = input(f"Enter arrival time (HH:MM) [{train_to_update['arrival_time']}]: ").strip() or train_to_update['arrival_time']
        total_seats_input = input(f"Enter total seats [{train_to_update['total_seats']}]: ").strip()
        if total_seats_input:
            try:
                new_total = int(total_seats_input)
                booked = train_to_update['total_seats'] - train_to_update['available_seats']
                train_to_update['total_seats'] = new_total
                train_to_update['available_seats'] = max(0, new_total - booked)
            except ValueError:
                print("Invalid total seats value, keeping previous value.")
        fare_input = input(f"Enter fare [{train_to_update['fare']}]: ").strip()
        if fare_input:
            try:
                train_to_update['fare'] = float(fare_input)
            except ValueError:
                print("Invalid fare value, keeping previous value.")
        save_json(valid.train_file, trains)
        print(f"Train with number {train_no} has been updated successfully.")

    def view_trains(self):
        trains = load_json(valid.train_file)
        if not trains:
            print("No trains available.")
            return
        print()
        self.print_train_header()
        for train_data in trains:
            Train = train.from_dict(train_data)
            print(f"{Train.train_no:<10} {Train.train_name:<20} {Train.source:<15} {Train.destination:<15} {Train.total_seats:<12} {Train.available_seats:<15} {Train.fare:<10}")

    def view_bookings(self):
        bookings = load_json(valid.booking_file)
        if not bookings:
            print("No bookings available.")
            return
        print("===== ALL BOOKINGS =====")
        for booking in bookings:
            ticket = Ticket.from_dict(booking)
            ticket.print_ticket()
            print()

    def search_train(self):
        trains = load_json(valid.train_file)
        if not trains:
            print("No trains available.")
            return
        train_no = input("Enter train number to search: ").strip()
        results = [t for t in trains if str(t["train_no"]) == train_no]
        if not results:
            print("No trains found with the given train number.")
            return
        print()
        for train_data in results:
            train.from_dict(train_data).display_train()
