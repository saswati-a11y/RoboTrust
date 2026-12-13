from robot_manager import (
    load_robots,
    show_all,
    show_healthy,
    show_faulty
)

from add_robot import add_robot
from search_robot import search_robot
from update_battery import update_battery
from delete_robot import delete_robot
from menu import display_menu


while True:

    # Reload robots every time so newly added robots appear immediately
    robots = load_robots()

    display_menu()

    choice = input("\nEnter your choice: ")

    if choice == "1":
        show_all(robots)

    elif choice == "2":
        show_healthy(robots)

    elif choice == "3":
        show_faulty(robots)

    elif choice == "4":
        add_robot()

    elif choice == "5":
        search_robot()

    elif choice == "6":
        update_battery()

    elif choice == "7":
        delete_robot()

    else:
        print("❌ Invalid Choice. Please try again.")
        break
    