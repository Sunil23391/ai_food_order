import mysql.connector

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'food_ordering_db',
    'connect_timeout': 5,
    'use_pure': True
}

def get_db_connection():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn  # ✅ return open connection

    except mysql.connector.Error as err:
        print(f"❌ DATABASE ERROR: {err}")
        return None

    except Exception as e:
        print(f"⚠️ GENERAL ERROR: {e}")
        return None