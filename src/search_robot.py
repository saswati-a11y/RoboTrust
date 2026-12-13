import csv


def search_robot():

    search = input("Enter Robot Name to Search: ").strip().lower()

    found = False

    with open("data/robots.csv", "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for robot in reader:

            if search in robot["name"].lower():

                found = True

                print("\n========== ROBOT FOUND ==========")
                print("Name        :", robot["name"])
                print("Battery     :", robot["battery"], "%")
                print("Temperature :", robot["temperature"], "°C")
                print("Sensor      :", robot["sensor"])
                print("----------------------------------")

    if not found:
        print("\n❌ Robot not found.")


