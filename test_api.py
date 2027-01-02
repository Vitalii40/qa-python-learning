import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com/posts"


@pytest.mark.parametrize("post_id, expected_status", [
    (1, 200),
    (2, 200),
    (9999, 404),
])
def test_post_status(post_id, expected_status):
    response = requests.get(f"{BASE_URL}/{post_id}")
    print(f"ID {post_id} -> {response.status_code}")
    assert response.status_code == expected_status
      
