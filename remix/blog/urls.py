from django.urls import path

from . import views

urlpatterns = [
    path("", views.post_list, name="post_list"),
    path("posts.json", views.post_json, name="post_json"),
    path("posts/<int:pk>/", views.post_detail, name="post_detail"),
]
