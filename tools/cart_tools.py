import json
from db_config import get_db_connection

def add_to_cart(item_name: str, quantity: int = 1):
    conn = None
    try:
        conn = get_db_connection()
        if not conn:
            return json.dumps({"status": "error", "message": "Could not connect to MySQL database. Please check if the service is running."})
        
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM menu WHERE name LIKE %s", (f"%{item_name}%",))
        item = cursor.fetchone()
        
        if not item:
            return json.dumps({"status": "error", "message": f"The item '{item_name}' is not on our menu."})

        cursor.execute("INSERT INTO cart (item_id, quantity) VALUES (%s, %s)", (item[0], quantity))
        conn.commit()
        return json.dumps({"status": "success", "message": f"Added {quantity} {item_name}"})
    
    except Exception as e:
        return json.dumps({"status": "error", "message": f"Database error: {str(e)}"})
    finally:
        if conn: conn.close()

def remove_from_cart(item_name: str):
    conn = None
    try:
        conn = get_db_connection()
        if not conn:
            return json.dumps({"status": "error", "message": "Database connection offline."})
            
        cursor = conn.cursor()
        cursor.execute("DELETE FROM cart WHERE item_id IN (SELECT id FROM menu WHERE name LIKE %s) LIMIT 1", (f"%{item_name}%",))
        conn.commit()
        
        if cursor.rowcount == 0:
            return json.dumps({"status": "error", "message": f"No '{item_name}' found in your cart to remove."})
            
        return json.dumps({"status": "success", "message": f"Removed {item_name}"})
    except Exception as e:
        return json.dumps({"status": "error", "message": str(e)})
    finally:
        if conn: conn.close()
