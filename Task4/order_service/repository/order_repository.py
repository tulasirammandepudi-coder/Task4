from db_config import get_connection

def create_order(user_id, product, quantity):
    conn = get_connection()
    cursor = conn.cursor()

    query = "INSERT INTO orders (user_id, product, quantity) VALUES (%s, %s, %s)"
    cursor.execute(query, (user_id, product, quantity))
    conn.commit()

    order_id = cursor.lastrowid

    cursor.close()
    conn.close()

    return order_id

def get_orders():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM orders")
    orders = cursor.fetchall()

    cursor.close()
    conn.close()

    return orders