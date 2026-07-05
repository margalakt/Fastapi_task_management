

def test_create_task(api_client, user):
    response = api_client.post(
        "/tasks",
        json={"title": "My Task", "user_id": user["id"]},
    )

    assert response.status_code == 201
    assert response.json()["title"] == "My Task"
    assert response.json()["user_id"] == user["id"]
    assert response.json()["is_completed"] is False


def test_create_task_invalid_user(api_client):
    response = api_client.post(
        "/tasks",
        json={"title": "Orphan Task", "user_id": 9999},
    )
    assert response.status_code == 404


def test_list_tasks(api_client, user, task):
    response = api_client.get("/tasks", params={"user_id": user["id"]})

    assert response.status_code == 200
    assert len(response.json()) >= 1
    assert response.json()[0]["id"] == task["id"]

def test_update_task(api_client, task):
    response = api_client.patch(
        f"/tasks/{task['id']}",
        json={"is_completed": True},
    )

    assert response.status_code == 200
    assert response.json()["is_completed"] is True
    assert response.json()["title"] == task["title"]


def test_delete_task(api_client, task):
    response = api_client.delete(f"/tasks/{task['id']}")
    assert response.status_code == 204

    response = api_client.get(f"/tasks/{task['id']}")
    assert response.status_code == 404