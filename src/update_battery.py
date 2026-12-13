import csv


def update_battery():

    robot_name = input("Enter Robot Name: ").strip().lower()

    rows = []
    found = False

    with open("data/robots.csv", "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for robot in reader:

            if robot["name"].strip().lower() == robot_name:

                found = True

                while True:
                    try:
                        battery = int(input("Enter New Battery Percentage: "))

                        if 0 <= battery <= 100:
                            robot["battery"] = battery
                            break

                        print("Battery must be between 0 and 100.")

                    except ValueError:
                        print("Enter numbers only.")

            rows.append(robot)

    if not found:
        print("\n❌ Robot not found.")
        return

    with open("data/robots.csv", "w", newline="", encoding="utf-8") as file:

        fieldnames = ["name", "battery", "temperature", "sensor"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        writer.writerows(rows)

    print("\n✅ Battery Updated Successfully!")