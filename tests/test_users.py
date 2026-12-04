import pytest
import requests


BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_user_status_code():
    response = requests.get(f"{BASE_URL}/users/1")

    assert response.status_code == 200

def test_get_user_data():
    response = requests.get(f"{BASE_URL}/users/1")

    user = response.json()

    assert user["id"] == 1
    assert user["name"] != ""
    assert user["email"] != ""

def test_get_multiple_users():
    for user_id in [1, 2, 3]:

        response = requests.get(
            f"{BASE_URL}/users/{user_id}"
        )

        assert response.status_code == 200

        user = response.json()

        assert user["id"] == user_id
        assert user["name"] != ""

@pytest.mark.parametrize("user_id", [1, 2, 3, 4, 5])
def test_users_with_different_ids(user_id):

    response = requests.get(f"{BASE_URL}/users/{user_id}")

    assert response.status_code == 200

    user = response.json()

    assert user["id"] == user_id
    assert user["name"] != ""

def test_get_user_not_found():

    response = requests.get(f"{BASE_URL}/users/999")

    assert response.status_code == 404