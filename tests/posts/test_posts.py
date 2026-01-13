import pytest

from src.utils.validators import assert_post_schema


@pytest.mark.posts
def test_get_all_posts_returns_list_of_valid_posts(posts_client):
    """
    Verify that GET /posts:
    - returns HTTP 200
    - returns a list
    - returns a non-empty list
    - each post respects the minimal schema
    """
    response = posts_client.get_all_posts()

    assert response.status_code == 200, "Status code is not 200 for /posts"

    data = response.json()
    assert isinstance(data, list), "Response from /posts is not a list"
    assert len(data) > 0, "Posts list is empty"

    for post in data:
        assert_post_schema(post)


@pytest.mark.posts
@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_get_posts_by_user(posts_client, user_id):
    """
    Verify that GET /posts filtered by user_id:
    - returns HTTP 200
    - all returned posts have userId equal to the requested user_id
    """
    response = posts_client.get_posts_by_user(user_id)

    assert response.status_code == 200, (
        f"Status code is not 200 for user_id={user_id}"
    )

    posts = response.json()

    # There may be zero posts, but if posts exist,
    # all of them must have the requested userId
    for post in posts:
        assert_post_schema(post)
        assert post["userId"] == user_id, (
            f"Post has userId {post['userId']} "
            f"but expected {user_id}"
        )


@pytest.mark.posts
@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_get_posts_by_multiple_user_ids(posts_client, user_id):
    """
    Verify that GET /posts?userId={id}:
    - returns HTTP 200
    - returns a list of posts
    - all returned posts belong to the given user_id
    """

    response = posts_client.get_posts_by_user(user_id)

    assert response.status_code == 200, (
        f"Expected status code 200 for user_id={user_id}, "
        f"but got {response.status_code}"
    )

    data = response.json()
    assert isinstance(data, list), "Response is not a list"

    # JSONPlaceholder returns an empty list for some valid IDs
    for post in data:
        assert post["userId"] == user_id, (
            f"Post userId {post['userId']} does not match requested user_id={user_id}"
        )

