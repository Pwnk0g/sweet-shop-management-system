def test_add_sweet(client):
    res = client.post("/api/sweets", json={
        "name": "Ladoo",
        "category": "Indian",
        "price": 10,
        "quantity": 5
    })
    assert res.status_code == 200

def test_list_sweets(client):
    res = client.get("/api/sweets")
    assert res.status_code == 200
