import pytest
import time


class TestPostsTimeout:
    """
    Tests demonstrating per-test timeout behavior
    using pytest.mark.timeout
    """

    @pytest.mark.timeout(2)
    def test_get_posts_exceeds_timeout(self, posts_client):
        """
        This test intentionally sleeps longer than allowed timeout
        to prove timeout enforcement.
        """

        # Simulate a slow operation (network / processing delay)
        time.sleep(3)

        # This assertion would normally pass,
        # but the test must FAIL due to timeout
        response = posts_client.get_posts()
        assert response.status_code == 200
