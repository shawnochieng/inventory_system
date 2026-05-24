import sys
import requests

BASE_URL = "http://localhost:5000/inventory"

def print_menu():
    print("\n=== Inventory Admin System Menu ===")
    print("1. View All Inventory Items")
    print("2. Search Item by ID")
    print("3. Add New Item (Manual Input)")
    print("4. Add Item via Barcode (External API)")
    print("5. Update Item Price/Stock")
    print("6. Delete an Item")
    print("7. Exit CLI App")

def main():
    while True:
        print_menu()
        choice = input("\nEnter your option (1-7): ").strip()
        
        try:
            if choice == "1":
                res = requests.get(BASE_URL)
                items = res.json()
                print("\n--- Current System Inventory ---")
                for i in items:
                    print(f"ID: {i['id']} | {i['product_name']} ({i['brands']}) - Price: ${i['price']} | Stock: {i['stock']}")
            
            elif choice == "2":
                idx = input("Enter Item ID to lookup: ").strip()
                res = requests.get(f"{BASE_URL}/{idx}")
                if res.status_code == 200:
                    print("\nItem Match Found:", res.json())
                else:
                    print("Error:", res.json().get("error"))
                    
            elif choice == "3":
                name = input("Product Name: ").strip()
                brand = input("Brand: ").strip()
                price = input("Unit Price: ").strip()
                stock = input("Initial Stock Count: ").strip()
                
                payload = {"product_name": name, "brands": brand, "price": price, "stock": stock}
                res = requests.post(BASE_URL, json=payload)
                print("Server Response Status:", res.status_code, res.json())
                
            elif choice == "4":
                barcode = input("Scan or Enter Product Barcode: ").strip()
                print("Fetching profile from OpenFoodFacts database standard queries...")
                lookup_res = requests.get(f"{BASE_URL}/lookup/{barcode}")
                
                if lookup_res.status_code == 200:
                    ext_info = lookup_res.json()
                    print("\nRetrieved API Profile Metadata:", ext_info)
                    price = input("Set Local Store Retail Price: ").strip()
                    stock = input("Set Initial Receiving Stock: ").strip()
                    
                    payload = {
                        "product_name": ext_info["product_name"],
                        "brands": ext_info["brands"],
                        "ingredients_text": ext_info["ingredients_text"],
                        "price": price,
                        "stock": stock
                    }
                    save_res = requests.post(BASE_URL, json=payload)
                    print("Item synchronized and stored into DB array!", save_res.json())
                else:
                    print("Failed lookup:", lookup_res.json().get("error"))
                    
            elif choice == "5":
                idx = input("Enter Item ID to alter: ").strip()
                price = input("New Price (Leave blank to keep current): ").strip()
                stock = input("New Stock level (Leave blank to keep current): ").strip()
                
                payload = {}
                if price: payload["price"] = price
                if stock: payload["stock"] = stock
                
                res = requests.patch(f"{BASE_URL}/{idx}", json=payload)
                print("Update operation complete:", res.json())
                
            elif choice == "6":
                idx = input("Enter Target ID to remove permanently: ").strip()
                res = requests.delete(f"{BASE_URL}/{idx}")
                print("Delete Status:", res.json())
                
            elif choice == "7":
                print("Exiting Administrator Management Session.")
                sys.exit(0)
            else:
                print("Invalid operational choice selected. Choose 1-7.")
        except requests.ConnectionError:
            print("System Network Error: Confirm your server is running on port 5000.")

if __name__ == '__main__':
    main()
