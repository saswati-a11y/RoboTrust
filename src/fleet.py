robots = [
    {
        "name": "Warehouse Bot",
        "battery": 90,
        "temperature": 36.5,
        "sensor": "Working"
    },
    {
        "name": "Delivery Bot",
        "battery": 25,
        "temperature": 40.2,
        "sensor": "Working"
    },
    {
        "name": "Hospital Bot",
        "battery": 75,
        "temperature": 37.1,
        "sensor": "Faulty"
    },
    
    {
    "name": "Security Bot",
    "battery": 18,
    "temperature": 42.0,
    "sensor": "Faulty"
}
    
]

print("\n========== ROBOT FLEET REPORT ==========\n")

for robot in robots:

    print("Robot Name :", robot["name"])
    print("Battery    :", robot["battery"], "%")
    print("Temperature:", robot["temperature"], "°C")
    print("Sensor     :", robot["sensor"])
    

    if robot["battery"] < 30 and robot["sensor"].lower() == "faulty":
        print("Priority : CRITICAL")
    elif robot["battery"] < 30:
        print("Priority : HIGH")
    elif robot["sensor"].lower() == "faulty":
        print("Priority : MEDIUM")
    else:
        print("Priority : LOW")

    print("-------------------------------------")