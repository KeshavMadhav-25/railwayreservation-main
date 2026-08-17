class users:
    def __init__(self, name, user_id, age, gender, phone, email, password):
        self.name = name
        self.user_id = user_id
        self.age = age
        self.gender = gender
        self.phone = phone
        self.email = email
        self.password = password

    def to_dict(self):
        return {
            "name": self.name,
            "user_id": self.user_id,
            "age": self.age,
            "gender": self.gender,
            "phone": self.phone,
            "email": self.email,
            "password": self.password
        }

    @staticmethod
    def from_dict(d):
        return users(d["name"], d["user_id"], d["age"], d["gender"], d["phone"], d["email"], d["password"])

    def view_profile(self):
        print("===== USER PROFILE =====")
        print(f"user name: {self.name}\n")
        print(f"user user_id:{self.user_id}\n")
        print(f"user age: {self.age}\n")
        print(f"user gender:{self.gender}\n")
        print(f"user email:{self.email}\n")
        print(f"user phone:{self.phone}\n")

    def changepassword(self, newpassword):
        self.password = newpassword


class train:
    def __init__(self, train_no, train_name, source, destination, departure_time, arrival_time, total_seats, available_seats, fare):
        self.train_no = train_no
        self.train_name = train_name
        self.source = source
        self.destination = destination
        self.departure_time = departure_time
        self.arrival_time = arrival_time
        self.total_seats = total_seats
        self.available_seats = available_seats
        self.fare = fare

    def to_dict(self):
        return {
            "train_no": self.train_no,
            "train_name": self.train_name,
            "source": self.source,
            "destination": self.destination,
            "departure_time": self.departure_time,
            "arrival_time": self.arrival_time,
            "total_seats": self.total_seats,
            "available_seats": self.available_seats,
            "fare": self.fare
        } 

    @staticmethod
    def from_dict(d):
        return train(
            d["train_no"],
            d["train_name"],
            d["source"],
            d["destination"],
            d["departure_time"],
            d["arrival_time"],
            d["total_seats"],
            d["available_seats"],
            d["fare"]
        )

    def display_train(self):
        print("===== TRAIN DETAILS =====")
        print(f"train_no : {self.train_no}")
        print(f"Train_name  : {self.train_name}")
        print(f"source  : {self.source}")
        print(f"destination  : {self.destination}")
        print(f"departure_time : {self.departure_time}")
        print(f"arrival_time  : {self.arrival_time}")
        print(f"total_seats  : {self.total_seats}")
        print(f"available_seats : {self.available_seats}")
        print(f"fare  : {self.fare}")

    def check_availability(self, number_of_passengers):
        return self.available_seats >= number_of_passengers

    def book_seat(self, seat_needed):
        if self.available_seats >= seat_needed:
            self.available_seats -= seat_needed
        else:
            print("seats are not available")
            print(self.available_seats)

    def cancel_seat(self, cancelseat=1):
        self.available_seats = min(self.total_seats, self.available_seats + cancelseat)


class passenger:
    def __init__(self, passenger_id, name, age, gender, berth_preference):
        self.passenger_id = passenger_id
        self.name = name
        self.age = age
        self.gender = gender
        self.berth_preference = berth_preference

    def to_dict(self):
        return {
            "passenger_id": self.passenger_id,
            "name": self.name,
            "age": self.age,
            "gender": self.gender,
            "berth_preference": self.berth_preference
        }

    @staticmethod
    def from_dict(d):
        return passenger(
            d["passenger_id"],
            d["name"],
            d["age"],
            d["gender"],
            d["berth_preference"]
        )

    def display_passenger(self):
        print("===== PASSENGER DETAILS =====")
        print(f"Passenger_id: {self.passenger_id}\n")
        print(f"name  : {self.name}\n")
        print(f"age : {self.age}\n")
        print(f"gender : {self.gender}\n")
        print(f"berth_preference : {self.berth_preference}\n")


class Ticket:
    def __init__(self, pnr, train_no, user, passenger, seat_no, booking_date, travel_date, status, fare):
        self.pnr = pnr
        self.train_no = train_no
        self.user = user
        self.passenger = passenger
        self.seat_no = seat_no
        self.booking_date = booking_date
        self.travel_date = travel_date
        self.status = status
        self.fare = fare
    def to_dict(self):
            passenger_data = self.passenger.to_dict() if hasattr(self.passenger, "to_dict") else self.passenger
            return {
                "pnr": self.pnr,
                "train_no": self.train_no,
                "user": self.user,
                "passenger": passenger_data,
                "seat_no": self.seat_no,
                "booking_date": self.booking_date,
                "travel_date": self.travel_date,
                "status": self.status,
                "fare": self.fare
            }
    @staticmethod
    def from_dict(d):
        passenger_data = d.get("passenger")
        passenger_obj = passenger.from_dict(passenger_data) if isinstance(passenger_data, dict) else passenger_data
        return Ticket(
            d.get("pnr"),
            d.get("train_no"),
            d.get("user"),
            passenger_obj,
            d.get("seat_no", "N/A"),
            d.get("booking_date", "N/A"),
            d.get("travel_date"),
            d.get("status", "Confirmed"),
            d.get("fare")
        )
    def generate_ticket(self):
        print("Ticket Generated Successfully")

    def cancel_ticket(self):
        self.status = "Cancelled"
        print("Ticket Cancelled Successfully")

    def print_ticket(self):
        print("===== TICKET =====")
        print(f"PNR: {self.pnr}\n")
        print(f"Train_No : {self.train_no}\n")
        print(f"User   : {self.user}\n")
        passenger_name = self.passenger.name if hasattr(self.passenger, "name") else self.passenger
        print(f"Passenger  : {passenger_name}\n")
        print(f"Seat No   : {self.seat_no}\n")
        print(f"Booking Date : {self.booking_date}\n")
        print(f"Travel Date : {self.travel_date}\n")
        print(f"Status  : {self.status}\n")
        print(f"Fare    : {self.fare}\n")

    

    
