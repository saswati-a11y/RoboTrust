def get_name():

    while True:

        name = input("Enter Robot Name: ").strip()

        if name == "":
            print("❌ Robot name cannot be empty.\n")
        else:
            return name


def get_battery():

    while True:

        try:

            battery = int(input("Enter Battery Percentage: "))

            if 0 <= battery <= 100:
                return battery

            print("❌ Battery must be between 0 and 100.\n")

        except ValueError:
            print("❌ Please enter numbers only.\n")


def get_temperature():

    while True:

        try:

            temperature = float(input("Enter Temperature (°C): "))

            if 0 <= temperature <= 100:
                return temperature

            print("❌ Temperature must be between 0 and 100.\n")

        except ValueError:
            print("❌ Please enter a valid temperature.\n")


def get_sensor():

    while True:

        sensor = input("Enter Sensor Status (Working/Faulty): ").strip().lower()

        if sensor == "working":
            return "Working"

        elif sensor == "faulty":
            return "Faulty"

        print("❌ Enter only Working or Faulty.\n")


print("\n========== ROBOT INPUT ==========\n")

name = get_name()
battery = get_battery()
temperature = get_temperature()
sensor = get_sensor()

print("\n========== ROBOT DETAILS ==========")
print("Robot Name :", name)
print("Battery    :", battery, "%")
print("Temperature:", temperature, "°C")
print("Sensor     :", sensor)
print("===================================")