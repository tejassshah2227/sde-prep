from flask import Flask, render_template, send_from_directory, jsonify, request
import json
import os

app = Flask(__name__)

# Load products from "database"
with open('products.json', 'r') as f:
    products = json.load(f)

# Serve frontend page
@app.route('/')
def index():
    return render_template('index.html')

# Serve the style file
@app.route('/static/<path:path>')
def send_static(path):
    return send_from_directory('static', path)

# API: Get products
@app.route('/api/products', methods=['GET'])
def get_products():
    return jsonify(products)

# API: Submit order
@app.route('/api/order', methods=['POST'])
def place_order():
    data = request.json
    customer_name = data.get('customerName')
    items = data.get('items')

    if not customer_name or not items:
        return jsonify({'message': 'Invalid order'}), 400

    print(f"New order from {customer_name}: {items}")

    # In real app: save to database
    return jsonify({'message': 'Order received!'})

# Run the server
if __name__ == '__main__':
    app.run(debug=True, port=3000)
