import pytest
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.utils import timezone

from blog.models import Comment, Post

pytestmark = pytest.mark.django_db


@pytest.fixture
def ada():
    return get_user_model().objects.create_user("ada")


@pytest.fixture
def grace():
    return get_user_model().objects.create_user("grace")


@pytest.fixture
def post(ada):
    return Post.objects.create(
        author=ada, title="Hello", text="World", published_date=timezone.now()
    )


@pytest.fixture
def draft(ada):
    return Post.objects.create(author=ada, title="Draft", text="Not yet")


@pytest.fixture
def api(client):
    return client


def login(api, user):
    api.force_login(user)


def send(api, method, url, data=None):
    return getattr(api, method)(url, data or {}, content_type="application/json")


def test_migrations_are_up_to_date():
    call_command("makemigrations", check=True, dry_run=True)


def test_list(api, post):
    data = api.get("/api/posts").json()

    assert data["count"] == 1
    assert (
        data["items"][0].items()
        >= {
            "id": post.pk,
            "author": "ada",
            "title": "Hello",
            "text": "World",
        }.items()
    )


def test_list_queries(api, post, grace, django_assert_num_queries):
    Post.objects.create(author=grace, title="Two", text="Two", published_date=timezone.now())

    with django_assert_num_queries(2):  # the count and the posts
        assert api.get("/api/posts").json()["count"] == 2


def test_only_the_author_sees_a_draft(api, draft, ada, grace):
    url = f"/api/posts/{draft.pk}"

    assert api.get(url).status_code == 404
    assert api.get(f"/api/posts/{draft.pk}/comments").status_code == 404
    login(api, grace)
    assert api.get(url).status_code == 404
    assert api.get("/api/posts").json()["count"] == 0
    login(api, ada)
    assert api.get(url).status_code == 200
    assert api.get("/api/posts").json()["count"] == 1


def test_writes_need_a_user(api, post):
    data = {"title": "New", "text": "Text"}

    assert send(api, "post", "/api/posts", data).status_code == 401
    assert send(api, "put", f"/api/posts/{post.pk}", data).status_code == 401
    assert send(api, "delete", f"/api/posts/{post.pk}").status_code == 401
    assert send(api, "post", f"/api/posts/{post.pk}/comments", data).status_code == 401


def test_create(api, ada):
    login(api, ada)
    response = send(api, "post", "/api/posts", {"title": "New", "text": "Text", "author": "grace"})

    assert response.status_code == 201
    assert response.json()["author"] == "ada"
    assert response.json()["published_date"] is None


@pytest.mark.parametrize(
    "change", [{"title": ""}, {"title": None}, {"title": "a" * 201}, {"published_date": "soon"}]
)
def test_create_invalid(api, ada, change):
    login(api, ada)
    data = {"title": "New", "text": "Text"} | change

    assert send(api, "post", "/api/posts", data).status_code == 422
    assert not Post.objects.exists()


def test_only_the_author_can_change_a_post(api, post, ada, grace):
    url = f"/api/posts/{post.pk}"
    data = {"title": "Changed", "text": "World"}

    login(api, grace)
    assert send(api, "put", url, data).status_code == 403
    assert send(api, "delete", url).status_code == 403
    login(api, ada)
    assert send(api, "put", url, data).json()["title"] == "Changed"
    assert send(api, "delete", url).status_code == 204
    assert not Post.objects.exists()


def test_comments(api, post, grace):
    url = f"/api/posts/{post.pk}/comments"
    login(api, grace)

    assert send(api, "post", url, {"text": ""}).status_code == 422
    assert send(api, "post", url, {"text": "Nice"}).status_code == 201
    assert Comment.objects.get().post == post
    assert api.get(url).json()["items"][0]["author"] == "grace"


def test_docs(client):
    assert client.get("/").url == "/api/docs"
    assert client.get("/api/docs").status_code == 200
    assert client.get("/api/openapi.json").json()["info"]["title"] == "Blog API"
