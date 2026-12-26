from datetime import datetime

from ninja import ModelSchema, Schema

from .models import Comment, Post


class PostIn(ModelSchema):
    class Meta:
        model = Post
        fields = ["title", "text", "published_date"]


class PostOut(Schema):
    id: int
    author: str
    title: str
    text: str
    created_date: datetime
    published_date: datetime | None

    @staticmethod
    def resolve_author(post):
        return post.author.get_username()


class CommentIn(ModelSchema):
    class Meta:
        model = Comment
        fields = ["text"]


class CommentOut(ModelSchema):
    class Meta:
        model = Comment
        fields = ["id", "author", "text", "created_date"]
