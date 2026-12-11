from robot_manager import (
    load_robots,
    show_all,
    show_healthy,
    show_faulty
)

robots = load_robots()

from menu import display_menu

while True:
    display_menu()
    choice = input("\nEnter your choice: ")

    if choice == "1":
        show_all(robots)

    elif choice == "2":
        show_healthy(robots)

    elif choice == "3":
        show_faulty(robots)

    elif choice == "4":
        print("\nThank you for using RoboTrust!")
        break

    else:
        print("Invalid Choice")