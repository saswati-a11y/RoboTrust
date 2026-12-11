class Robot:
    def __init__(self, name, battery, temperature, speed):
        self.name = name
        self.battery = battery
        self.temperature = temperature
        self.speed = speed

    def display_status(self):
        print("\n========== ROBOT STATUS ==========")
        print("Robot Name :", self.name)
        print("Battery    :", self.battery, "%")
        print("Temperature:", self.temperature, "°C")
        print("Robot Speed    :", self.speed, "m/s")
        if self.battery < 30:
            print("Battery Status : Low Battery")
        else:
            print("Battery Status : Healthy")

        print("==================================")


robot1 = Robot("Warehouse Bot", 90, 36.8,45)
robot2 = Robot("Delivery Bot", 20, 41.5,78)

robot1.display_status()
robot2.display_status()