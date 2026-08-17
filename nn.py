logged_users = set()

while True:
    print("\n===== MENU =====")
    print("1. Login")
    print("2. Logout")
    print("3. Check User")
    print("4. Show Logged Users")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        user = input("Enter username: ")

        if user in logged_users:
            print(user, "is already logged in.")
        else:
            logged_users.add(user)
            print(user, "logged in successfully.")

    elif choice == 2:
        user = input("Enter username: ")

        if user in logged_users:
            logged_users.remove(user)
            print(user, "logged out successfully.")
        else:
            print(user, "is not logged in.")

    elif choice == 3:
        user = input("Enter username: ")

        if user in logged_users:
            print(user, "is online.")
        else:
            print(user, "is offline.")

    elif choice == 4:
        if len(logged_users) == 0:
            print("No users are currently logged in.")
        else:
            print("Logged Users:", logged_users)

    elif choice == 5:
        print("Program Closed.")
        break

    else:
        print("Invalid Choice!")