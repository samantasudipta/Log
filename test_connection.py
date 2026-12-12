from db import get_db_connection

connection = None

try:
    connection = get_db_connection()

    if connection and connection.is_connected():
        print("Successfully connected to MySQL!")
        print("Database:", connection.database)

except Exception as error:
    print("Connection failed:", error)

finally:
    if connection and connection.is_connected():
        connection.close()
        print("Database connection closed.")