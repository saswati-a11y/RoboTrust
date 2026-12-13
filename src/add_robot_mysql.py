import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1029",
    database="robotrust"
)

cursor = connection.cursor()

name = input("Enter Robot Name: ")
battery = int(input("Enter Battery Percentage: "))
temperature = float(input("Enter Temperature: "))
sensor = input("Enter Sensor Status (Working/Faulty): ")

query = """
INSERT INTO robots (name, battery, temperature, sensor)
VALUES (%s, %s, %s, %s)
"""

values = (name, battery, temperature, sensor)

cursor.execute(query, values)

connection.commit()

print("✅ Robot Added Successfully!")

cursor.close()
connection.close()