import csv


def delete_robot():

    robot_name = input("Enter Robot Name to Delete: ").strip().lower()

    rows = []
    found = False

    with open("data/robots.csv", "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for robot in reader:

            if robot["name"].strip().lower() == robot_name:
                found = True
                continue

            rows.append(robot)

    if not found:
        print("\n❌ Robot not found.")
        return

    with open("data/robots.csv", "w", newline="", encoding="utf-8") as file:

        fieldnames = ["name", "battery", "temperature", "sensor"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(rows)

    print("\n✅ Robot Deleted Successfully!")