import mysql.connector

def delete_robot():

    name = input("Enter Robot Name to delete: ")

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1029",
        database="robotrust"
    )

    cursor = connection.cursor()

    # Check if the robot exists
    query = "SELECT * FROM robots WHERE name = %s"
    cursor.execute(query, (name,))
    robot = cursor.fetchone()

    if robot:

        confirm = input(f"Are you sure you want to delete '{name}'? (yes/no): ")

        if confirm.lower() == "yes":

            delete_query = "DELETE FROM robots WHERE name = %s"
            cursor.execute(delete_query, (name,))
            connection.commit()

            print("\nRobot deleted successfully!")

        else:
            print("\nDeletion cancelled.")

    else:
        print("\nRobot not found.")

    cursor.close()
    connection.close()

delete_robot()