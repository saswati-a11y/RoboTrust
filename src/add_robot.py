import csv
import os


def add_robot():

    print("Current Folder:", os.getcwd())

    name = input("Enter Robot Name: ").strip()

    while True:
        try:
            battery = int(input("Enter Battery Percentage: "))

            if 0 <= battery <= 100:
                break

            print("❌ Battery must be between 0 and 100.")

        except ValueError:
            print("❌ Enter numbers only.")

    while True:
        try:
            temperature = float(input("Enter Temperature: "))

            if 0 <= temperature <= 100:
                break

            print("❌ Temperature must be between 0 and 100.")

        except ValueError:
            print("❌ Enter a valid temperature.")

    while True:

        sensor = input("Enter Sensor Status (Working/Faulty): ").strip().lower()

        if sensor == "working":
            sensor = "Working"
            break

        elif sensor == "faulty":
            sensor = "Faulty"
            break

        print("❌ Enter only Working or Faulty.")

    # Append robot to CSV
    with open("data/robots.csv", "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([name, battery, temperature, sensor])

        # Ensure data is written immediately
        file.flush()

    print("\n✅ Robot Added Successfully!")

    # Display the updated CSV contents
    print("\nUpdated robots.csv:\n")

    with open("data/robots.csv", "r", encoding="utf-8") as file:
        print(file.read())


# Run the program
add_robot()