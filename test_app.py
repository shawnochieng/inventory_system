import pytest
from unittest.mock import patch
from app import app, inventory_db

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        # Reset Mock state before execution block
        inventory_db.clear()
        inventory_db.append({
            "id": 1,
            "product_name": "Test Milk",
            "brands": "Silk",
            "ingredients_text": "Water, Almonds",
            "price": 3.99,
            "stock": 10
        })
        yield client

def test_get_all_inventory(client):
    response = client.get('/inventory')
    assert response.status_code == 200
    assert len(response.json) == 1

def test_add_item(client):
    new_payload = {"product_name": "Apple Juice", "brands": "Mott", "price": 1.99, "stock": 50}
    response = client.post('/inventory', json=new_payload)
    assert response.status_code == 201
    assert response.json["product_name"] == "Apple Juice"

def test_patch_item(client):
    response = client.patch('/inventory/1', json={"stock": 99})
    assert response.status_code == 200
    assert response.json["stock"] == 99

def test_delete_item(client):
    response = client.delete('/inventory/1')
    assert response.status_code == 200
    # Confirm object was flushed out
    check = client.get('/inventory/1')
    assert check.status_code == 404

@patch('app.requests.get')
def test_external_api_lookup(mock_get, client):
    # Simulate valid structural payload returning from external tracking system
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "status": 1,
        "product": {
            "product_name": "Mock API Chips",
            "brands": "Lay's",
            "ingredients_text": "Potatoes, Oil, Salt"
        }
    }
    
    response = client.get('/inventory/lookup/12345678')
    assert response.status_code == 200
    assert response.json["product_name"] == "Mock API Chips"
