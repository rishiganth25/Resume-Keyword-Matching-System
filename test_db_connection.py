
from modules.database import connect_db


connection = connect_db()

if connection is not None:

    cursor = connection.cursor()

    cursor.execute("SELECT DATABASE()")

    result = cursor.fetchone()

    print("Connected Database:", result[0])

    cursor.close()
    connection.close()

    print("Database connection closed.")

else:
    print("Unable to connect to database.")
