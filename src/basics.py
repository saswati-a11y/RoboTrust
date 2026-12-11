robot_name = input("Enter Robot Name: ")
battery = int(input("Enter Battery Percentage: "))
temperature = float(input("Enter Temperature (°C): "))
sensor = input("Sensor Status (Working/Faulty): ")
speed= float(input("Enter Robot Speed (m/s): "))
print("\n========== ROBOT HEALTH REPORT ==========")

print("Robot Name :", robot_name)
print("Battery    :", battery, "%")
print("Temperature:", temperature, "°C")
print("Sensor     :", sensor)
print("Robot Speed    :", speed)

if battery < 30:
    battery_status = "Low Battery"
else:
    battery_status = "Healthy"

print("Battery Status:", battery_status)

if sensor.lower() == "working":
    print("Overall Robot Status: HEALTHY")
else:
    print("Overall Robot Status: FAULT DETECTED")

print("=========================================")