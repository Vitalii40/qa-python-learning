import requests

BASE_URL = "https://jsonplaceholder.typicode.com/posts"


def test_get_post():
    response = requests.get(f"{BASE_URL}/1")
    data = response.json()

    print("Статус:", response.status_code)
    print("Тело:", data)

    assert response.status_code == 200
    assert data["id"] == 1
    assert data["userId"] == 1
    assert "title" in data


def test_get_post_not_found():
    response = requests.get(f"{BASE_URL}/9999")
    print("Статус 404 теста:", response.status_code)

    assert response.status_code == 404


def test_create_post():
    payload = {
        "title": "Тестовый пост QA",
        "body": "Проверка POST из pytest",
        "userId": 1
    }
    response = requests.post(BASE_URL, json=payload)
    data = response.json()

    print("Статус POST:", response.status_code)
    print("Ответ POST:", data)

    assert response.status_code == 201
    assert data["title"] == "Тестовый пост QA"
    assert data["userId"] == 1
    assert "id" in data
    