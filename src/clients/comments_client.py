from src.clients.base_client import BaseClient


class CommentsClient(BaseClient):

    def get_comments_for_post(self, post_id: int):
        return self.get("/comments", params={"postId": post_id})

    # 🔹 backward compatibility (contract with tests)
    def get_comments_by_post(self, post_id: int):
        return self.get_comments_for_post(post_id)
