def test_get_all_albums_returns_list(albums_client):
    response = albums_client.get_all_albums()

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


def test_get_albums_by_user_returns_only_user_albums(albums_client):
    user_id = 1
    response = albums_client.get_albums_by_user(user_id)

    assert response.status_code == 200

    albums = response.json()
    assert isinstance(albums, list)

    for album in albums:
        assert album["userId"] == user_id
