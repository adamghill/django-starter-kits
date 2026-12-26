import datetime

from dj_typed_models import Char, DateTime, ForeignKey, Text, TypedModel
from django.conf import settings
from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone


class PostQuerySet(models.QuerySet):
    def published(self):
        return self.filter(published_date__lte=timezone.now())


class Post(TypedModel, ordering=["-created_date"]):
    author: User = ForeignKey(settings.AUTH_USER_MODEL, related_name="posts")
    title: str = Char(max_length=200)
    text: str = Text()
    created_date: datetime.datetime = DateTime(auto_now_add=True)
    # A post without this is a draft
    published_date: datetime.datetime | None = None

    objects = PostQuerySet.as_manager()

    def __str__(self) -> str:
        return self.title


class Comment(TypedModel, ordering=["created_date"]):
    post: Post = ForeignKey(related_name="comments")
    author: str = Char(max_length=200)
    text: str = Text()
    created_date: datetime.datetime = DateTime(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.author}: {self.text[:50]}"
