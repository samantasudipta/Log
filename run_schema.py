
from db import get_db_connection

connection = None
cursor = None

try:
    # Connect to MySQL
    connection = get_db_connection()

    # Create a cursor
    cursor = connection.cursor()

    # Read the SQL schema file
    with open("database/schema.sql", "r", encoding="utf-8") as file:
        sql_script = file.read()

    # Execute SQL statements
    for statement in sql_script.split(";"):
        if statement.strip():
            cursor.execute(statement)

    print("Database schema executed successfully!")

except Exception as error:
    print("Error executing schema:", error)

finally:
    if cursor:
        cursor.close()

    if connection and connection.is_connected():
        connection.close()
