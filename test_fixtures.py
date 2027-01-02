import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com/posts"


@pytest.fixture
def new_post():
    """Фикстура: создаёт пост перед тестом и возвращает его данные."""
    payload = {
        "title": "Пост из фикстуры",
        "body": "Создан перед тестом",
        "userId": 1
    }
    response = requests.post(BASE_URL, json=payload)
    data = response.json()
    return data


def test_post_created(new_post):
    """Проверяем, что фикстура вернула созданный пост."""
    print("Данные из фикстуры:", new_post)
    assert new_post["title"] == "Пост из фикстуры"
    assert new_post["userId"] == 1
    assert "id" in new_post


def test_post_id_is_number(new_post):
    """Ещё один тест, использующий ту же фикстуру."""
    assert isinstance(new_post["id"], int)