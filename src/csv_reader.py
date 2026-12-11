import csv

print("\n========== ROBOT FLEET REPORT ==========\n")

with open("data/robots.csv", "r") as file:

    reader = csv.DictReader(file)

    for robot in reader:

        battery = int(robot["battery"])
        temperature = float(robot["temperature"])
        sensor = robot["sensor"]

        print("Robot Name :", robot["name"])
        print("Battery    :", battery, "%")
        print("Temperature:", temperature, "°C")
        print("Sensor     :", sensor)

        if battery < 30:
            print("Battery Status : Low Battery")
        else:
            print("Battery Status : Healthy")

        if sensor.lower() == "working":
            print("Overall Status : HEALTHY")
        else:
            print("Overall Status : FAULT DETECTED")

        print("--------------------------------------")