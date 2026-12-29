
from flask import Flask, redirect, url_for
import os

app = Flask(__name__)

# Electronic Products
products = [
    {"id": 1, "name": "Laptop", "price": 45000},
    {"id": 2, "name": "Mobile Phone", "price": 15000},
    {"id": 3, "name": "Headphones", "price": 1200},
    {"id": 4, "name": "Smart Watch", "price": 2500},
    {"id": 5, "name": "Keyboard", "price": 800},
    {"id": 6, "name": "Mouse", "price": 500},
    {"id": 7, "name": "Bluetooth Speaker", "price": 1500},
    {"id": 8, "name": "Television", "price": 25000},
    {"id": 9, "name": "Power Bank", "price": 1000},
    {"id": 10, "name": "Charger", "price": 400}
]

cart = []
orders = []

# Common CSS Design
style = """
<style>
body {
    background-color: lavender;
    font-family: Arial, sans-serif;
    padding: 20px;
    min-height: 100vh;
}

h1 {
    text-align: center;
    color: darkblue;
}

h2 {
    color: darkblue;
}

p {
    font-size: 18px;
}

a {
    color: blue;
    font-size: 17px;
    text-decoration: none;
}

a:hover {
    color: red;
    text-decoration: underline;
}

button {
    background-color: darkblue;
    color: white;
    padding: 8px 15px;
    border: none;
    border-radius: 5px;
    cursor: pointer;
}
</style>
"""

# Homepage
@app.route("/")
def home():
    return f"""
    <html>
    <head>
        <title>Online Electronic Store</title>
        {style}
    </head>
    <body>

        <h1>ONLINE ELECTRONIC STORE</h1>

        <h2>Welcome to Electronic Shopping</h2>

        <p>Python Flask Cloud Application</p>

        <a href="/products">View Products</a>
        <br><br>

        <a href="/cart">View Cart</a>
        <br><br>

        <a href="/orders">Place Order</a>

    </body>
    </html>
    """

# View Products
@app.route("/products")
def view_products():

    result = f"""
    <html>
    <head>
        <title>Electronic Products</title>
        {style}
    </head>
    <body>

        <h1>Electronic Products</h1>
    """

    for item in products:
        result += f"""
        <p>
            {item['id']}. {item['name']}
            - Rs.{item['price']}
            <a href="/add/{item['id']}">
                Add to Cart
            </a>
        </p>
        """

    result += """
        <br>
        <a href="/cart">View Cart</a>
        <br><br>
        <a href="/">Home</a>

    </body>
    </html>
    """

    return result

# Add Product to Cart
@app.route("/add/<int:product_id>")
def add_cart(product_id):

    for item in products:
        if item["id"] == product_id:
            cart.append(item)
            return redirect(url_for("view_cart"))

    return "Product not found", 404

# View Cart
@app.route("/cart")
def view_cart():

    result = f"""
    <html>
    <head>
        <title>Shopping Cart</title>
        {style}
    </head>
    <body>

        <h1>Shopping Cart</h1>
    """

    if not cart:
        result += "<p>Your cart is empty</p>"

    else:
        total = 0

        for item in cart:
            result += f"""
            <p>
                {item['name']} - Rs.{item['price']}
            </p>
            """
            total += item["price"]

        result += f"""
        <h2>Total Amount: Rs.{total}</h2>
        """

    result += """
        <br>
        <a href="/products">Continue Shopping</a>
        <br><br>
        <a href="/orders">Place Order</a>
        <br><br>
        <a href="/">Home</a>

    </body>
    </html>
    """

    return result

# Place Order
@app.route("/orders")
def place_order():

    if not cart:
        return f"""
        <html>
        <head>
            <title>Order</title>
            {style}
        </head>
        <body>

            <h1>Cart is Empty</h1>

            <a href="/products">View Products</a>
            <br><br>
            <a href="/">Home</a>

        </body>
        </html>
        """

    total = sum(item["price"] for item in cart)

    order = {
        "order_id": len(orders) + 1,
        "total": total,
        "status": "Order confirmed"
    }

    orders.append(order)

    cart.clear()

    return f"""
    <html>
    <head>
        <title>Order Confirmation</title>
        {style}
    </head>
    <body>

        <h1>Order Confirmed!</h1>

        <h2>Order ID: {order['order_id']}</h2>

        <h2>Total Amount: Rs.{order['total']}</h2>

        <h3>{order['status']}</h3>

        <a href="/">Back to Home</a>

    </body>
    </html>
    """

# Run Application
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )
