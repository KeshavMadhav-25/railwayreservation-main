from service import ReservationSystem, AdminPanel
from valid import pause


def print_main_menu():
    print("Train Reservation System")
    print("1. Register")
    print("2. Login")
    print("3. Admin Login")
    print("4. Exit")


def print_user_dashboard():
    print("User Dashboard")
    print("1. Search for Trains")
    print("2. Book a ticket")
    print("3. View My Bookings")
    print("4. Cancel a Booking")
    print("5. View Profile")
    print("6. change password")
    print("7. logout")


def print_admin_menu():
    print("Admin Menu")
    print("1. Add Train")
    print("2. View All Trains")
    print("3. Update Train Details")
    print("4. Delete Train")
    print("5. View All Bookings")
    print("6. search trains")
    print("7. Logout")


def user_dashboard(system: ReservationSystem):
    while True:
        print_user_dashboard()
        choice = input("Enter your choice: ")

        if choice == "1":
            system.search_train()
        elif choice == "2":
            system.book_ticket()
        elif choice == "3":
            system.view_bookings()
        elif choice == "4":
            system.cancel_ticket()
        elif choice == "5":
            system.view_profile()
        elif choice == "6":
            system.change_password()
        elif choice == "7":
            system.logout()
            break
        else:
            print("Invalid choice. Please try again.")
        pause()


def admin_dashboard():
    admin_panel = AdminPanel()
    while True:
        print_admin_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            admin_panel.add_train()
        elif choice == "2":
            admin_panel.view_trains()
        elif choice == "3":
            admin_panel.update_train()
        elif choice == "4":
            admin_panel.delete_train()
        elif choice == "5":
            admin_panel.view_bookings()
        elif choice == "6":
            admin_panel.search_train()
        elif choice == "7":
            print("Logging out...")
            break
        else:
            print("Invalid choice. Please try again.")
        pause()


def main():
    system = ReservationSystem()
    while True:
        print_main_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            system.register_user()
            pause()
        elif choice == "2":
            user = system.login()
            if user:
                user_dashboard(system)
            pause()
        elif choice == "3":
            if system.admin_login():
                admin_dashboard()
            pause()
        elif choice == "4":
            print("Exiting the program...")
            system.exit()
            break
        else:
            print("Invalid choice. Please try again.")
            pause()


if __name__ == "__main__":
    main()
