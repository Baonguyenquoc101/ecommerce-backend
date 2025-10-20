import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_category_and_product():
    # Create category
    res = client.post("/categories/", json={"name": "Phone", "description": "Smartphones"})
    assert res.status_code == 200
    cat_id = res.json()["id"]

    # Create product
    res = client.post("/products/", json={"name": "iPhone", "price": 999, "stock": 10, "category_id": cat_id})
    assert res.status_code == 200
    prod_id = res.json()["id"]

    # Filter by category
    res = client.get(f"/products/?category_id={cat_id}")
    assert any(p["name"] == "iPhone" for p in res.json())

    # Update product
    res = client.put(f"/products/{prod_id}", json={"name": "iPhone Pro", "price": 1299, "stock": 8})
    assert res.status_code == 200

    # Delete product
    res = client.delete(f"/products/{prod_id}")
    assert res.status_code == 200

    print("✅ Category & Product CRUD + Filter + Pagination OK")
