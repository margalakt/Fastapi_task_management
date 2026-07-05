import uuid
from app import models


def test_user_persisted_in_db(api_client, db_client):
    email = f"test_{uuid.uuid4().hex}@example.com"
    name = "DB User"

    response = api_client.post(
        "/users",
        json={
            "email": email,
            "name": name,
        },
    )
    assert response.status_code == 201

    data = response.json()
    assert data["email"] == email
    assert data["name"] == name

    user = db_client.query(models.User).filter(
        models.User.email == email
    ).first()

    assert user is not None
    assert user.id == data["id"]
    assert user.name == name


def test_task_persisted_in_db(api_client, db_client):
    email = f"test_{uuid.uuid4().hex}@example.com"
    name = "Rel User"

    user_response = api_client.post(
        "/users",
        json={
            "email": email,
            "name": name,
        },
    )
    user_data = user_response.json()
    user_id = user_data["id"]

    title = "Related Task"
    description = "Do something"

    response = api_client.post(
        "/tasks",
        json={
            "title": title,
            "description": description,
            "user_id": user_id,
        },
    )
    assert response.status_code == 201

    data = response.json()
    assert data["title"] == title
    assert data["description"] == description
    assert data["user_id"] == user_id
    assert data["is_completed"] is False

    task = db_client.query(models.Task).filter(
        models.Task.id == data["id"]
    ).first()

    assert task is not None
    assert task.title == title
    assert task.description == description
    assert task.user_id == user_id
    assert task.owner.email == email
