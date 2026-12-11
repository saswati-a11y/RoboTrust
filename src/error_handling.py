def get_battery():
    while True:
        try:
            battery = int(input("Enter Battery Percentage: "))

            if battery < 0 or battery > 100:
                print("Battery must be between 0 and 100.\n")
                continue

            return battery

        except ValueError:
            print("Please enter numbers only.\n")


battery = get_battery()

print("\nBattery Entered:", battery, "%")

def get_temperature():
    while True:
        try:
            temperature = float(input("Enter Temperature: "))

            if temperature < 0 or temperature > 100:
                print("Temperature seems invalid.\n")
                continue

            return temperature

        except ValueError:
            print("Enter a valid number.\n")
            
temperature = get_temperature()

print("Temperature:", temperature)


def get_sensorstatus():
    while True:
        try:
            sensor_status = input("Enter Sensor Status (Working/Faulty): ").strip().lower()

            if sensor_status not in ["working", "faulty"]:
                print("Invalid sensor status. Please enter 'Working' or 'Faulty'.\n")
                continue

            return sensor_status

        except ValueError:
            print("Enter a valid sensor status.\n")

sensor_status = get_sensorstatus()

print("Sensor Status:", sensor_status)
                