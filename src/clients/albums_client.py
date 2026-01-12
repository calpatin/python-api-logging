from src.clients.base_client import BaseClient


class AlbumsClient(BaseClient):
    def get_all_albums(self):
        return self.get("/albums")

    def get_albums_by_user(self, user_id: int):
        return self.get("/albums", params={"userId": user_id})
