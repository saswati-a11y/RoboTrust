def get_name():

    while True:

        name = input("Enter Robot Name: ").strip()

        if name == "":
            print("❌ Name cannot be empty.\n")

        else:
            return name


def get_battery():

    while True:

        try:

            battery = int(input("Enter Battery Percentage: "))

            if 0 <= battery <= 100:
                return battery

            print("❌ Battery should be between 0 and 100.\n")

        except ValueError:

            print("❌ Enter numbers only.\n")


def get_temperature():

    while True:

        try:

            temperature = float(input("Enter Temperature: "))

            if 0 <= temperature <= 100:
                return temperature

            print("❌ Temperature should be between 0 and 100.\n")

        except ValueError:

            print("❌ Enter valid temperature.\n")


def get_sensor():

    while True:

        sensor = input("Enter Sensor Status (Working/Faulty): ").strip().lower()

        if sensor == "working":
            return "Working"

        elif sensor == "faulty":
            return "Faulty"

        print("❌ Enter only Working or Faulty.\n")