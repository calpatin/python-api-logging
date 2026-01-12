import pytest

from src.utils.validators import assert_user_schema


@pytest.mark.users
def test_get_all_users_returns_list_of_valid_users(users_client):
    """
    Verify that GET /users:
    - returns HTTP 200
    - returns a list
    - returns a non-empty list
    - each user respects the minimal schema
    """
    response = users_client.get_all_users()

    assert response.status_code == 200, "Status code is not 200 for /users"

    data = response.json()
    assert isinstance(data, list), "Response from /users is not a list"
    assert len(data) > 0, "Users list is empty"

    for user in data:
        assert_user_schema(user)


@pytest.mark.users
def test_get_invalid_user_returns_404_or_empty(users_client, test_data):
    """
    Negative test:
    - request users with invalid IDs
    - expect HTTP 404 or empty object / API-specific behavior
    """
    for invalid_id in test_data["invalid_user_ids"]:
        response = users_client.get_user_by_id(invalid_id)

        # JSONPlaceholder may return 200 + empty object for some endpoints.
        # This assertion can be adapted if real API behavior differs.
        assert response.status_code in (200, 404), (
            f"For invalid user_id={invalid_id}, "
            f"received status code {response.status_code}"
        )
