import mysql.connector

def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="fakewebsite",
            autocommit=True
        )
        cursor = conn.cursor(dictionary=True, buffered=True)
        print("Database Connected Successfully")
        return conn, cursor

    except Exception as e:
        print("Database Error:", e)
        return None, None