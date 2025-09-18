from flask import Flask, jsonify, send_file, render_template
import stripe
import os

app = Flask(__name__)
stripe.api_key = os.environ.get("STRIPE_SECRET_KEY")  # Use environment variable for security

# Replace this with your live domain (Render, Railway, etc.)
YOUR_DOMAIN = os.environ.get("DOMAIN_URL", "https://your-site.com")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/create-checkout-session", methods=["POST"])
def create_checkout_session():
    try:
        session = stripe.checkout.Session.create(
            payment_method_types=["card"],
            line_items=[{
                'price_data': {
                    'currency': 'usd',
                    'product_data': {'name': 'Farm Management System App'},
                    'unit_amount': 1000,  # $10
                },
                'quantity': 1,
            }],
            mode="payment",
            success_url=f"{YOUR_DOMAIN}/success",
            cancel_url=f"{YOUR_DOMAIN}/cancel"
        )
        return jsonify({'id': session.id})
    except Exception as e:
        return jsonify(error=str(e)), 403

@app.route("/success")
def success():
    # Serve the Python file after successful payment
    return send_file("FarmManagementSystem.py", as_attachment=True)

@app.route("/cancel")
def cancel():
    return "Payment canceled. You can go back and try again."

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)