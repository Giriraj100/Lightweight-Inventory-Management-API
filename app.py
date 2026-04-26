import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)
DB_NAME = 'inventory.db'

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db_connection() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                price REAL NOT NULL
            )
        ''')
        conn.commit()

@app.route('/')
def index():
    return jsonify({
        'message': 'Welcome to the Lightweight Inventory API',
        'endpoints': {
            'get_all_products': '/products',
            'get_product_by_id': '/products/<id>',
            'create_product': '/products (POST)',
            'update_product': '/products/<id> (PUT)',
            'delete_product': '/products/<id> (DELETE)'
        }
    })

@app.route('/products', methods=['GET'])
def get_products():
    with get_db_connection() as conn:
        cursor = conn.execute('SELECT * FROM products')
        products = cursor.fetchall()
        return jsonify([dict(p) for p in products])

@app.route('/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    with get_db_connection() as conn:
        cursor = conn.execute('SELECT * FROM products WHERE id = ?', (product_id,))
        product = cursor.fetchone()
        if product is None:
            return jsonify({'error': 'Product not found'}), 404
        return jsonify(dict(product))

@app.route('/products', methods=['POST'])
def create_product():
    data = request.get_json()
    if not data or not all(k in data for k in ('name', 'quantity', 'price')):
        return jsonify({'error': 'Missing required fields'}), 400
    
    with get_db_connection() as conn:
        cursor = conn.execute(
            'INSERT INTO products (name, quantity, price) VALUES (?, ?, ?)',
            (data['name'], data['quantity'], data['price'])
        )
        conn.commit()
        product_id = cursor.lastrowid
        return jsonify({'id': product_id, **data}), 201

@app.route('/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    with get_db_connection() as conn:
        cursor = conn.execute('SELECT * FROM products WHERE id = ?', (product_id,))
        product = cursor.fetchone()
        if product is None:
            return jsonify({'error': 'Product not found'}), 404
        
        name = data.get('name', product['name'])
        quantity = data.get('quantity', product['quantity'])
        price = data.get('price', product['price'])
        
        conn.execute(
            'UPDATE products SET name = ?, quantity = ?, price = ? WHERE id = ?',
            (name, quantity, price, product_id)
        )
        conn.commit()
        return jsonify({'id': product_id, 'name': name, 'quantity': quantity, 'price': price})

@app.route('/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    with get_db_connection() as conn:
        cursor = conn.execute('SELECT * FROM products WHERE id = ?', (product_id,))
        product = cursor.fetchone()
        if product is None:
            return jsonify({'error': 'Product not found'}), 404
            
        conn.execute('DELETE FROM products WHERE id = ?', (product_id,))
        conn.commit()
        return jsonify({'message': 'Product deleted'}), 200

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
