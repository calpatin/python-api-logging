import pytest

from src.utils.validators import (
    assert_user_schema,
    assert_post_schema,
    assert_comment_schema,
)


@pytest.mark.consistency
def test_user_posts_comments_multi_layer_consistency(
    users_client,
    posts_client,
    comments_client,
):
    """
    Multi-layer consistency test:
    user -> posts -> comments

    Steps:
    1. Choose a user_id
    2. Get first 3 posts of that user
    3. For each post, get comments
    4. Validate:
       - comments belong to the post
       - userId -> post -> comment relationship is coherent
       - all objects respect schema
    """

    # Choose a user
    user_id = 1

    user_response = users_client.get_user_by_id(user_id)
    assert user_response.status_code == 200

    user = user_response.json()
    assert_user_schema(user)

    # Get posts for user (limit to first 3)
    posts_response = posts_client.get_posts_by_user(user_id)
    assert posts_response.status_code == 200

    posts = posts_response.json()
    assert len(posts) >= 3, "User must have at least 3 posts"

    selected_posts = posts[:3]

    # Iterate posts and validate comments
    for post in selected_posts:
        assert_post_schema(post)

        # user -> post consistency
        assert post["userId"] == user_id, (
            f"Post {post['id']} does not belong to user {user_id}"
        )

        post_id = post["id"]

        comments_response = comments_client.get_comments_by_post(post_id)
        assert comments_response.status_code == 200

        comments = comments_response.json()
        assert len(comments) > 0, (
            f"Post {post_id} has no comments"
        )

        for comment in comments:
            assert_comment_schema(comment)

            # post -> comment consistency
            assert comment["postId"] == post_id, (
                f"Comment {comment['id']} does not belong to post {post_id}"
            )
