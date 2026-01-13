import pytest

from src.utils.validators import assert_post_schema, assert_comment_schema


@pytest.mark.consistency
def test_user_posts_and_comments_relationship(posts_client, comments_client):
    """
    More complex consistency scenario:

    - choose a user_id (e.g. 1)
    - retrieve posts for that user
    - select one post from the list
    - retrieve comments for that post
    - verify that:
        * comments belong to the selected post
        * comment schema is valid
    """

    # Choose a user
    user_id = 1

    # Retrieve posts for the given user_id
    posts_response = posts_client.get_posts_by_user(user_id)
    assert posts_response.status_code == 200, (
        "Did not receive HTTP 200 for posts by user"
    )

    posts = posts_response.json()
    assert len(posts) > 0, (
        f"User {user_id} has no posts in the API."
    )

    # Select a post from the list
    first_post = posts[0]
    assert_post_schema(first_post)
    post_id = first_post["id"]

    # Retrieve comments for the selected post
    comments_response = comments_client.get_comments_by_post(post_id)
    assert comments_response.status_code == 200, (
        "Did not receive HTTP 200 for comments by post"
    )

    comments = comments_response.json()
    assert len(comments) > 0, (
        f"Post {post_id} has no comments in the API."
    )

    # Verify consistency between posts and comments
    for comment in comments:
        assert_comment_schema(comment)
        assert comment["postId"] == post_id, (
            f"Comment has postId {comment['postId']} "
            f"but expected postId={post_id}"
        )
