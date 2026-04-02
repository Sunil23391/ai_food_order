import mysql.connector
import sys

# 1. Direct credentials to bypass db_config for testing
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',  # Update this
    'database': 'food_ordering_db',
    'connect_timeout': 5,     # Forced 5-second timeout
    'use_pure': True          # Bypasses binary C-extensions that might hang
}

def test():
    print("--- 🔍 Step 1: Checking if script runs ---")
    try:
        print(f"--- 🔍 Step 2: Attempting connection to {DB_CONFIG['host']} ---")
        conn = mysql.connector.connect(**DB_CONFIG)
        
        if conn.is_connected():
            print("✅ Step 3: SUCCESS! Connected to MySQL.")
            cursor = conn.cursor()
            cursor.execute("SELECT DATABASE();")
            db_name = cursor.fetchone()
            print(f"✅ Step 4: Active Database: {db_name[0]}")
            conn.close()
        else:
            print("❌ Step 3: Failed to connect without error message.")
            
    except mysql.connector.Error as err:
        print(f"❌ DATABASE ERROR: {err}")
    except Exception as e:
        print(f"⚠️ GENERAL ERROR: {e}")
    finally:
        print("--- 🏁 Test Finished ---")

if __name__ == "__main__":
    test()
