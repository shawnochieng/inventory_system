from flask import Flask, jsonify, request
import requests

app = Flask(__name__)

# Mock database reference
inventory_db = [
    {
        "id": 1,
        "product_name": "Organic Almond Milk",
        "brands": "Silk",
        "ingredients_text": "Filtered water, almonds, cane sugar",
        "price": 3.99,
        "stock": 45
    },
    {
        "id": 2,
        "product_name": "Dark Chocolate 70%",
        "brands": "Lindt",
        "ingredients_text": "Cocoa mass, sugar, cocoa butter",
        "price": 2.50,
        "stock": 120
    }
]


# Helper function: Fetch details from External OpenFoodFacts API
def fetch_external_product(barcode):
    url = f"https://world.openfoodfacts.org/api/v2/product/{barcode}.json"
    headers = {"User-Agent": "InventoryAdminPortal/1.0 (admin@example.com)"}
    try:
        response = requests.get(url, headers=headers, timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data.get("status") == 1:
                prod = data.get("product", {})
                return {
                    "product_name": prod.get("product_name", "Unknown Item"),
                    "brands": prod.get("brands", "Unknown Brand"),
                    "ingredients_text": prod.get("ingredients_text", "No ingredients listed")
                }
    except requests.RequestException:
        pass
    return None

# 1. READ ALL (GET /inventory)
@app.route('/inventory', methods=['GET'])
def get_all_items():
    return jsonify(inventory_db), 200

# 2. READ ONE (GET /inventory/<id>)
@app.route('/inventory/<int:item_id>', methods=['GET'])
def get_single_item(item_id):
    item = next((i for i in inventory_db if i["id"] == item_id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    return jsonify(item), 200

# 3. CREATE (POST /inventory)
@app.route('/inventory', methods=['POST'])
def add_inventory_item():
    data = request.get_json() or {}
    
    # Validation
    if not data.get("product_name") or "price" not in data or "stock" not in data:
        return jsonify({"error": "Missing required fields (product_name, price, stock)"}), 400
        
    new_id = max([i["id"] for i in inventory_db], default=0) + 1
    
    new_item = {
        "id": new_id,
        "product_name": data["product_name"],
        "brands": data.get("brands", "Generic"),
        "ingredients_text": data.get("ingredients_text", "N/A"),
        "price": float(data["price"]),
        "stock": int(data["stock"])
    }
    inventory_db.append(new_item)
    return jsonify(new_item), 201

# 4. UPDATE (PATCH /inventory/<id>)
@app.route('/inventory/<int:item_id>', methods=['PATCH'])
def update_inventory_item(item_id):
    item = next((i for i in inventory_db if i["id"] == item_id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404
        
    data = request.get_json() or {}
    if "price" in data:
        item["price"] = float(data["price"])
    if "stock" in data:
        item["stock"] = int(data["stock"])
    if "product_name" in data:
        item["product_name"] = data["product_name"]
        
    return jsonify(item), 200

# 5. DELETE (DELETE /inventory/<id>)
@app.route('/inventory/<int:item_id>', methods=['DELETE'])
def delete_inventory_item(item_id):
    global inventory_db
    item = next((i for i in inventory_db if i["id"] == item_id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404
        
    inventory_db = [i for i in inventory_db if i["id"] != item_id]
    return jsonify({"message": "Product removed successfully"}), 200

# 6. EXTERNAL API LOOKUP ENDPOINT (GET /inventory/lookup/<barcode>)
@app.route('/inventory/lookup/<string:barcode>', methods=['GET'])
def lookup_external_item(barcode):
    ext_data = fetch_external_product(barcode)
    if not ext_data:
        return jsonify({"error": "Product barcode not found on OpenFoodFacts"}), 404
    return jsonify(ext_data), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)
