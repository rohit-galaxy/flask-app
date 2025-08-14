import mysql.connector
from models.data.db_config import db_config

def insert_user(name, email, status):
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()

    check_query = "SELECT COUNT(*) FROM users WHERE email = %s"
    cursor.execute(check_query, (email,))
    (count,) = cursor.fetchone()

    if count > 0:
        cursor.close()
        conn.close()
        return False  

    insert_query = "INSERT INTO users (name, email, status) VALUES (%s, %s, %s)"
    cursor.execute(insert_query, (name, email, status))
    conn.commit()
    cursor.close()
    conn.close()
    return True