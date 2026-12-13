import mysql.connector

def update_robot():

    name = input("Enter Robot Name: ")

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1029",
        database="robotrust"
    )

    cursor = connection.cursor()

    # Check if robot exists
    query = "SELECT * FROM robots WHERE name = %s"
    cursor.execute(query, (name,))
    robot = cursor.fetchone()

    if robot:

        print("\nWhat do you want to update?")
        print("1. Battery")
        print("2. Temperature")
        print("3. Status")

        choice = input("Enter your choice: ")

        if choice == "1":
            new_battery = int(input("Enter new Battery: "))
            update_query = "UPDATE robots SET battery = %s WHERE name = %s"
            cursor.execute(update_query, (new_battery, name))

        elif choice == "2":
            new_temperature = float(input("Enter new Temperature: "))
            update_query = "UPDATE robots SET temperature = %s WHERE name = %s"
            cursor.execute(update_query, (new_temperature, name))

        elif choice == "3":
            new_status = input("Enter new Status: ")
            update_query = "UPDATE robots SET status = %s WHERE name = %s"
            cursor.execute(update_query, (new_status, name))

        else:
            print("Invalid choice!")
            cursor.close()
            connection.close()
            return

        connection.commit()
        print("\nRobot updated successfully!")

    else:
        print("\nRobot not found.")

    cursor.close()
    connection.close()

update_robot()