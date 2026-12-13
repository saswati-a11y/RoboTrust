import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1029",
    database="robotrust"
)

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS robots(
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    battery INT,
    temperature FLOAT,
    sensor VARCHAR(20)
)
""")

connection.commit()

print("✅ Robots table created successfully!")

cursor.close()
connection.close()