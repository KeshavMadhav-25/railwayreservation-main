import json
import os
import re
import uuid
import datetime

filepath = os.path.dirname(os.path.abspath(__file__))
datasdir = os.path.join(filepath, "data")
user_file = os.path.join(datasdir, "user.json")
train_file = os.path.join(datasdir, "train.json")
booking_file = os.path.join(datasdir, "booking.json")
class ReservationError(Exception):
    """Base exception for all Railway Reservation System errors."""
    pass
 
 
class InvalidCredentialsError(ReservationError):
    """Raised when login username/password is incorrect."""
    pass
 
 
class DuplicateEmailError(ReservationError):
    """Raised when a user tries to register with an email already in use."""
    pass
 
 
class UserNotFoundError(ReservationError):
    """Raised when a requested user does not exist."""
    pass
 
 
class TrainNotFoundError(ReservationError):
    """Raised when a train number does not exist in the system."""
    pass
 
 
class SeatNotAvailableError(ReservationError):
    """Raised when there are not enough seats available for booking."""
    pass
 
 
class InvalidInputError(ReservationError):
    """Raised when user input fails validation."""
    pass
 
 
class TicketNotFoundError(ReservationError):
    """Raised when a PNR does not match any existing ticket."""
    pass

def load_json(file):
    try:
        if not os.path.exists(file):
            return []
        with open(file, "r") as f:
            content = f.read().strip()
            if not content:
                return []
            return json.loads(content)
    except FileNotFoundError:
        raise FileNotFoundError(f"File {file} not found.")
    except json.JSONDecodeError:
        raise ReservationError(f"File {file} contains invalid JSON.")

def save_json(file, data):
    try:
        os.makedirs(os.path.dirname(file), exist_ok=True)
        with open(file, "w") as f:
            json.dump(data, f, indent=2)
    except OSError as e:
        raise ReservationError(f"Error saving to {file}: {e}")


def validate_name(prompt="Enter your name: "):
    name = input(prompt).strip()
    if not name:
        raise InvalidInputError("Name cannot be empty")
    if not re.match(r"^[A-Za-z ]{3,50}$", name):
        raise InvalidInputError("Name must be 3-50 characters long and contain only letters and spaces")
    return name.strip().title()


def validate_email(prompt="Enter your email: "):
    pattern = r"^[\w\.\-]+@[\w\.\-]+\.\w+$"
    email = input(prompt).strip().lower()
    if not re.match(pattern, email):
        raise InvalidInputError("Invalid email format")
    return email.strip().lower()


def validate_password(prompt="Enter your password: "):
    pattern = r"^(?=.*[A-Za-z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!%*#?&]{8,}$"
    password = input(prompt).strip()
    if not password or not re.match(pattern, password):
        raise InvalidInputError("Password must be at least 8 characters long")
    return password


def validate_age(prompt="Enter your age: "):
    try:
        age_input = input(prompt).strip()
        if not age_input.isdigit():
            print("Age must be a valid number")
        age = int(age_input)
    except (ValueError, TypeError):
        raise InvalidInputError("Age must be a valid number")
    if age < 1 or age > 100:
            raise InvalidInputError("Age must be between 1 and 100")
    return age


def validate_travel_date(prompt="Enter travel date (DD-MM-YYYY): "):
    date_input = input(prompt).strip()
    try:
        travel_date = datetime.datetime.strptime(date_input, "%d-%m-%Y").date()
    except (ValueError, AttributeError):
        raise InvalidInputError("Invalid date format. Please use DD-MM-YYYY.")
    if travel_date < datetime.date.today():
        raise InvalidInputError("Travel date cannot be in the past.")
    return travel_date.strftime("%d-%m-%Y")


def validate_seat_no(seat_no, total_seats, available_seats):
    if seat_no < 1 or seat_no > total_seats:
        raise InvalidInputError(f"Seat number must be between 1 and {total_seats}")
    if seat_no <= available_seats:
        return "Seat available"
    else:
        raise SeatNotAvailableError(f"Seat number {seat_no} is not available. Only {available_seats} seats are available.")


def validate_gender(prompt="Enter your gender (Male/Female/Other): "):
    gender = input(prompt).strip().title()
    if gender not in ("Male", "Female", "Other"):
        raise InvalidInputError("Gender must be 'Male', 'Female', or 'Other'")
    return gender


def validate_phone(prompt="Enter your phone number: "):
    phone = input(prompt).strip()
    if not re.match(r"^[6-9]\d{9}$", phone):
        raise InvalidInputError("Invalid phone number. It must be a 10-digit number starting with 6, 7, 8, or 9.")
    return phone


def generate_pnr():
    return "pnr" + str(uuid.uuid4().int)[:10]


def pause():
    input("Press Enter to continue...")
