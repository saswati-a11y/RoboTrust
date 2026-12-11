import csv

def load_robots():
    robots = []

    with open("data/robots.csv", "r") as file:
        reader = csv.DictReader(file)

        for robot in reader:
            robot["battery"] = int(robot["battery"])
            robot["temperature"] = float(robot["temperature"])
            robots.append(robot)

    return robots


def show_all(robots):
    print("\n========== ALL ROBOTS ==========\n")

    for robot in robots:
        print("Robot Name :", robot["name"])
        print("Battery    :", robot["battery"], "%")
        print("Temperature:", robot["temperature"], "°C")
        print("Sensor     :", robot["sensor"])
        print("---------------------------------")


def show_healthy(robots):
    print("\n========== HEALTHY ROBOTS ==========\n")

    found = False

    for robot in robots:
        if robot["battery"] >= 30 and robot["sensor"].lower() == "working":
            found = True
            print(robot["name"])
            print("Battery:", robot["battery"], "%")
            print("---------------------------------")

    if not found:
        print("No Healthy Robots Found")


def show_faulty(robots):
    print("\n========== FAULTY ROBOTS ==========\n")

    found = False

    for robot in robots:
        if robot["battery"] < 30 or robot["sensor"].lower() == "faulty":
            found = True
            print(robot["name"])
            print("Battery:", robot["battery"], "%")
            print("Sensor :", robot["sensor"])
            print("---------------------------------")

    if not found:
        print("No Faulty Robots Found")