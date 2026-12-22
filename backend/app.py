from flask import Flask, jsonify, request, session
import mysql.connector
from flask import g
import os

app = Flask(__name__)

app.secret_key = os.environ.get('SECRET_KEY')

def get_db():
    if 'db' not in g:
        g.db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'db'),
            user=os.environ.get('DB_USER'),
            password=os.environ.get('DB_PASSWORD'),
            database=os.environ.get('DB_NAME', 'ecommerce')
        )
    return g.db

def get_cursor():
    return get_db().cursor(dictionary=True)

@app.teardown_appcontext
def close_db(error):
    db = g.pop('db', None)
    if db is not None:
        db.close()
@app.route('/api/products', methods=['GET'])
def get_products():
    cursor = get_cursor()
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    cursor.close()

    return jsonify(products)
@app.route('/api/cart/<int:product_id>', methods=['POST'])
def add_to_cart(product_id):
    cart = session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    session['cart'] = cart

    return jsonify({
        'message': 'Product added to cart',
        'cart': cart
    }), 200


@app.route('/api/cart', methods=['GET'])
def get_cart():
    cart = session.get('cart', {})
    items = []
    total = 0

    cursor = get_cursor()

    for pid, qty in cart.items():
        cursor.execute(
            "SELECT * FROM products WHERE id = %s",
            (pid,)
        )
        product = cursor.fetchone()

        if product:
            product['quantity'] = qty
            product['subtotal'] = float(product['price']) * qty
            total += product['subtotal']
            items.append(product)

    cursor.close()

    return jsonify({
        'items': items,
        'total': total
    })
@app.route('/api/checkout', methods=['POST'])
def checkout():
    cart = session.get('cart', {})

    if not cart:
        return jsonify({'error': 'Cart is empty'}), 400

    db = get_db()
    cursor = db.cursor()

    try:
        for pid, qty in cart.items():
            cursor.execute(
                "INSERT INTO orders (product_id, quantity) VALUES (%s, %s)",
                (pid, qty)
            )

        db.commit()
        session.pop('cart', None)

        return jsonify({'message': 'Order placed successfully'}), 201

    except mysql.connector.Error:
        db.rollback()
        return jsonify({'error': 'Could not place order'}), 500

    finally:
        cursor.close()
@app.route('/api/admin/products', methods=['GET'])
def admin_products():
    cursor = get_cursor()
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    cursor.close()

    return jsonify(products)


@app.route('/api/admin/products', methods=['POST'])
def add_product():
    data = request.get_json()

    if not data:
        return jsonify({'error': 'JSON data required'}), 400

    name = data.get('name')
    price = data.get('price')
    description = data.get('description')
    image = data.get('image', '')

    if not name or price is None or not description:
        return jsonify({'error': 'Missing required fields'}), 400

    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO products (name, price, description, image) VALUES (%s, %s, %s, %s)",
        (name, price, description, image)
    )

    db.commit()
    cursor.close()

    return jsonify({'message': 'Product added successfully'}), 201


@app.route('/api/admin/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "DELETE FROM products WHERE id = %s",
        (product_id,)
    )

    db.commit()
    deleted = cursor.rowcount
    cursor.close()

    if deleted == 0:
        return jsonify({'error': 'Product not found'}), 404

    return jsonify({'message': 'Product deleted successfully'})
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
