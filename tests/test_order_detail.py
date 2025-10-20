from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_order_detail_flow():
    email = "order_detail_tester@example.com"
    password = "123456"

    client.post("/auth/register", json={"email": email, "password": password, "full_name": "Order Tester"})
    res = client.post("/auth/login", data={"username": email, "password": password})
    token = res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # create category + product
    res = client.post("/categories/", json={"name": "Tech"})
    cat_id = res.json()["id"]
    res = client.post("/products/", json={"name": "Laptop", "price": 999, "stock": 5, "category_id": cat_id})
    prod_id = res.json()["id"]

    # add to cart & create order
    client.post("/cart/", json={"product_id": prod_id, "quantity": 2, "price": 999}, headers=headers)
    res = client.post("/orders/", headers=headers)
    order_id = res.json()["id"]

    # verify detail
    res = client.get(f"/orders/{order_id}", headers=headers)
    data = res.json()
    assert res.status_code == 200
    assert len(data["items"]) > 0
    assert data["items"][0]["product_id"] == prod_id
