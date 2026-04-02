from flask import Flask, render_template, request, jsonify
import database
import json

app = Flask(__name__)

# Initialize DB on startup
database.init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/products', methods=['GET'])
def get_products():
    conn = database.get_db()
    c = conn.cursor()
    c.execute('SELECT * FROM products')
    rows = c.fetchall()
    products = [dict(row) for row in rows]
    conn.close()
    return jsonify(products)

@app.route('/api/orders', methods=['POST'])
def create_order():
    data = request.json
    order_number = data.get('order_number')
    customer_phone = data.get('customer_phone')
    items = json.dumps(data.get('items', []))
    total_amount = data.get('total_amount')
    payment_method = data.get('payment_method')
    status = data.get('status', 'pending')
    created_at = data.get('created_at')

    conn = database.get_db()
    c = conn.cursor()
    c.execute('''INSERT INTO orders (order_number, customer_phone, items, total_amount, payment_method, status, created_at)
                 VALUES (?, ?, ?, ?, ?, ?, ?)''', 
                 (order_number, customer_phone, items, total_amount, payment_method, status, created_at))
    conn.commit()
    conn.close()
    return jsonify({"success": True, "message": "Order saved"})

@app.route('/api/mpesa/stkpush', methods=['POST'])
def mpesa_stkpush():
    data = request.json
    phone_number = data.get('phoneNumber')
    amount = data.get('amount')
    account_reference = data.get('accountReference')
    
    # This is a simulator. It simulates a successful M-PESA STK Push request accepted by Safaricom.
    # In reality, you would use Daraja API requests to the Safaricom endpoints here.
    print(f"[M-PESA SIMULATOR] STK Push sent to {phone_number} for KES {amount}. Ref: {account_reference}")
    
    return jsonify({
        "success": True, 
        "message": "STK Push request accepted. Please enter PIN on your phone.",
        "ResponseCode": "0",
        "ResponseDescription": "Success. Request accepted for processing",
        "CustomerMessage": "Success. Request accepted for processing"
    })

if __name__ == '__main__':
    app.run(debug=True, port=3000)
