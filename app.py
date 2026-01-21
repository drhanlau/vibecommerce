from flask import Flask, render_template, jsonify
from google_sheets import get_spreadsheet

app = Flask(__name__)


def fetch_products():
    """Fetch products from Google Sheet."""
    spreadsheet = get_spreadsheet()
    worksheet = spreadsheet.sheet1
    return worksheet.get_all_records()


@app.route("/")
def index():
    """Render the ecommerce page."""
    return render_template("index.html")


@app.route("/api/products")
def api_products():
    """API endpoint to get products."""
    products = fetch_products()
    return jsonify(products)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
