from flask import Flask, render_template, request, jsonify
from db_config import get_db_connection
from ai_engine import ai_chat

app = Flask(__name__)

@app.route('/')
def index(): return render_template('index.html')

@app.route('/menu')
def get_menu():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM menu")
        items = cursor.fetchall()

        return jsonify(items)

    except Exception as e:
        print("❌ /menu ERROR:", e)
        return jsonify({"error": str(e)}), 500

    finally:
        print('hello')
        # try:
        #     if cursor: cursor.close()
        #     if conn: conn.close()
        # except:
        #     pass

@app.route('/cart', methods=['GET'])
def get_cart():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        # Join cart with menu to get item names and prices
        query = """
            SELECT m.name, m.price, c.quantity 
            FROM cart c 
            JOIN menu m ON c.item_id = m.id
        """
        cursor.execute(query)
        cart_items = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(cart_items)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/chat', methods=['POST'])
def chat_route():
    data = request.json
    reply = ai_chat(data.get('history', []))
    return jsonify({"reply": reply})

if __name__ == '__main__': app.run(debug=True)
