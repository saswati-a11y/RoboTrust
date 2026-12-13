import mysql.connector

def search_robot():

    name = input("Enter Robot Name to search: ")

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1029",
        database="robotrust"
    )

    cursor = connection.cursor()

    query = "SELECT * FROM robots WHERE name = %s"

    cursor.execute(query, (name,))

    robot = cursor.fetchone()

    if robot:
        print("\nRobot Found")
        print("-------------------------")
        print("Robot ID :", robot[0])
        print("Robot Name :", robot[1])
        print("Battery    :", robot[2])
        print("Temperature    :", robot[3])
        print("Status  :", robot[4])

    else:
        print("\nRobot not found.")

    cursor.close()
    connection.close()

search_robot()