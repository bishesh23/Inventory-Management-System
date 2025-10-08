from flask import Flask, render_template, request, jsonify
from database_module import init_db, add_product, get_products, update_product, delete_product, search_products
import webbrowser


app = Flask(__name__)
init_db()  # Create database & table if missing

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/products', methods=['GET'])
def api_get_products():
    products = get_products()
    return jsonify(products)

@app.route('/api/products', methods=['POST'])
def api_add_product():
    data = request.json
    name = data.get('name')
    quantity = int(data.get('quantity', 0))
    price = float(data.get('price', 0))
    add_product(name, quantity, price)
    return jsonify({'status': 'ok'})

@app.route('/api/products/<int:pid>', methods=['PUT'])
def api_update_product(pid):
    data = request.json
    quantity = int(data.get('quantity', 0))
    price = float(data.get('price', 0))
    update_product(pid, quantity, price)
    return jsonify({'status': 'ok'})

@app.route('/api/products/<int:pid>', methods=['DELETE'])
def api_delete_product(pid):
    delete_product(pid)
    return jsonify({'status': 'ok'})

@app.route('/api/search')
def api_search():
    q = request.args.get('q', '')
    products = search_products(q)
    return jsonify(products)

if __name__ == '__main__':
    import webbrowser
    webbrowser.open("http://127.0.0.1:8000")
    app.run(host="0.0.0.0", port=8000, debug=True)
