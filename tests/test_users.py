import uuid

def test_create_user(api_client):
    email = f"user_{uuid.uuid4().hex[:8]}@example.com"
    response = api_client.post(
        "/users",
        json={"email": email, "name": "Test User"},
    )

    assert response.status_code == 201
    data = response.json()
    assert data["email"] == email
    assert data["name"] == "Test User"
    assert "id" in data


def test_create_duplicate_user(api_client):
    email = f"dup_{uuid.uuid4().hex[:8]}@example.com"
    payload = {"email": email, "name": "User One"}

    response1 = api_client.post("/users", json=payload)
    assert response1.status_code == 201

    response2 = api_client.post("/users", json=payload)
    assert response2.status_code == 400


def test_list_users(api_client, user):
    response = api_client.get("/users")

    assert response.status_code == 200

    users = response.json()
    assert isinstance(users, list)
    assert any(u["id"] == user["id"] for u in users)


def test_get_user(api_client, user):
    response = api_client.get(f"/users/{user['id']}")

    assert response.status_code == 200

    data = response.json()
    assert data["id"] == user["id"]
    assert data["email"] == user["email"]
    assert data["name"] == user["name"]
