def test_register(client):
    res = client.post("/api/auth/register", json={
        "email": "test@test.com",
        "password": "1234"
    })
    assert res.status_code == 200

def test_login(client):
    res = client.post("/api/auth/login", json={
        "email": "test@test.com",
        "password": "1234"
    })
    assert "token" in res.json()
