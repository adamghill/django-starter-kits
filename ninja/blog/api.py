from django.shortcuts import get_object_or_404
from ninja import Router, Status
from ninja.errors import HttpError
from ninja.pagination import paginate
from ninja.security import django_auth

from .models import Comment, Post
from .schemas import CommentIn, CommentOut, PostIn, PostOut

# Anyone can read, but only logged in users can write: see `auth=django_auth`
router = Router()


def save(instance, data):
    for name, value in data.dict().items():
        setattr(instance, name, value)

    # Schemas only check types. This also checks things like blank values: see config/api.py
    instance.full_clean()
    instance.save()

    return instance


def get_post_or_404(request, post_id):
    posts = Post.objects.select_related("author").visible_to(request.user)

    return get_object_or_404(posts, pk=post_id)


def get_own_post(request, post_id):
    post = get_post_or_404(request, post_id)

    if post.author != request.user:
        raise HttpError(403, "Only the author can change a post")

    return post


@router.get("/posts", response=list[PostOut])
@paginate
def list_posts(request):
    return Post.objects.select_related("author").visible_to(request.user)


@router.post("/posts", response={201: PostOut}, auth=django_auth)
def create_post(request, data: PostIn):
    return Status(201, save(Post(author=request.user), data))


@router.get("/posts/{post_id}", response=PostOut)
def get_post(request, post_id: int):
    return get_post_or_404(request, post_id)


@router.put("/posts/{post_id}", response=PostOut, auth=django_auth)
def update_post(request, post_id: int, data: PostIn):
    return save(get_own_post(request, post_id), data)


@router.delete("/posts/{post_id}", response={204: None}, auth=django_auth)
def delete_post(request, post_id: int):
    get_own_post(request, post_id).delete()

    return Status(204, None)


@router.get("/posts/{post_id}/comments", response=list[CommentOut])
@paginate
def list_comments(request, post_id: int):
    return get_post_or_404(request, post_id).comments.all()


@router.post("/posts/{post_id}/comments", response={201: CommentOut}, auth=django_auth)
def create_comment(request, post_id: int, data: CommentIn):
    post = get_post_or_404(request, post_id)
    comment = Comment(post=post, author=request.user.get_username())

    return Status(201, save(comment, data))
