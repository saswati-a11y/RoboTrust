import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1029",
    database="robotrust"
)

cursor = connection.cursor()

query = "SELECT * FROM robots"

cursor.execute(query)

robots = cursor.fetchall()

print("\n========== ALL ROBOTS ==========\n")

for robot in robots:
    print("ID          :", robot[0])
    print("Name        :", robot[1])
    print("Battery     :", robot[2], "%")
    print("Temperature :", robot[3], "°C")
    print("Sensor      :", robot[4])
    print("--------------------------------")

cursor.close()
connection.close()