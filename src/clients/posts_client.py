from src.clients.base_client import BaseClient


class PostsClient(BaseClient):

    def get_all_posts(self):
        return self.get("/posts")

    def get_posts_by_user(self, user_id: int):
        return self.get("/posts", params={"userId": user_id})
