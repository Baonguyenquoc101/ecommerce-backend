import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_cart_and_order_flow():
    # 1. Register + Login
    email = "cart_tester@example.com"
    password = "123456"
    client.post("/auth/register", json={"email": email, "password": password, "full_name": "Cart Tester"})
    res = client.post("/auth/login", data={"username": email, "password": password})
    token = res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 2. Create Category + Product
    res = client.post("/categories/", json={"name": "Books"})
    cat_id = res.json()["id"]
    res = client.post("/products/", json={"name": "Python 101", "price": 20, "stock": 5, "category_id": cat_id})
    prod_id = res.json()["id"]

    # 3. Add to cart
    res = client.post("/cart/", json={"product_id": prod_id, "quantity": 2, "price": 20}, headers=headers)
    assert res.status_code == 200

    # 4. Create order
    res = client.post("/orders/", headers=headers)
    assert res.status_code == 200
    order_id = res.json()["id"]   # ✅ Đổi từ order_id → id

    # 5. List orders
    res = client.get("/orders/", headers=headers)
    assert any(o["id"] == order_id for o in res.json())

    print("✅ Cart → Order flow works perfectly")
