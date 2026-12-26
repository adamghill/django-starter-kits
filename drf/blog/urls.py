from django.urls import path
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register("posts", views.PostViewSet)

urlpatterns = [
    *router.urls,
    path("posts/<int:post_id>/comments/", views.CommentList.as_view(), name="post-comments"),
]
