def assert_user_schema(user: dict):
    """
    Validate the structure and basic content of a user object.
    """

    # Structural validation
    for key in ("id", "name", "username", "email"):
        assert key in user, f"User is missing required field: {key}"

    # Email validation
    email = user["email"]
    assert isinstance(email, str), "User email is not a string"
    assert "@" in email, f"Invalid email format: {email}"


def assert_post_schema(post: dict):
    """
    Validate the structure and basic content of a post object.
    """

    # Structural validation
    for key in ("userId", "id", "title", "body"):
        assert key in post, f"Post is missing required field: {key}"

    # Content validation
    title = post["title"]
    assert isinstance(title, str), "Post title is not a string"
    assert len(title.strip()) >= 3, (
        f"Post title is too short (min 3 chars): '{title}'"
    )


def assert_comment_schema(comment: dict):
    """
    Validate the structure of a comment object.
    """

    for key in ("postId", "id", "name", "email", "body"):
        assert key in comment, f"Comment is missing required field: {key}"
