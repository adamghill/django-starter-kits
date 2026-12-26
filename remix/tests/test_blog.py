import datetime

import pytest
from django.contrib.auth import get_user_model
from django.core import mail
from django.core.management import call_command
from django.db import connection
from django.urls import reverse
from django.utils import timezone

from blog.models import Comment, Post

pytestmark = pytest.mark.django_db


@pytest.fixture(autouse=True)
def _run_in_this_thread(settings):
    # dj-raincheck's threads would get their own in-memory database
    settings.RAINCHECK_RUN_ASYNC = False


@pytest.fixture
def ada():
    return get_user_model().objects.create_user("ada", "ada@example.com")


@pytest.fixture
def post(ada):
    published_date = datetime.datetime(2025, 1, 2, 12, tzinfo=datetime.UTC)
    return Post.objects.create(
        author=ada, title="It's a post", text="One\n\nTwo", published_date=published_date
    )


def test_models_match_the_migration():
    call_command("makemigrations", check=True, dry_run=True)


def test_sqlite_is_tuned():
    with connection.cursor() as cursor:
        assert cursor.execute("PRAGMA synchronous").fetchone() == (1,)
        assert cursor.execute("PRAGMA cache_size").fetchone() == (2000,)


def test_empty_list(client):
    assert "No posts yet." in client.get("/").text


def test_list(client, post):
    html = client.get("/").text

    assert "It&#x27;s a post</a> by ada" in html
    assert "Jan. 2, 2025" in html
    assert "No posts yet." not in html
    assert "<dj-" not in html
    assert "dj-for" not in html


def test_json(client, post):
    assert client.get("/posts.json").json() == [
        {"id": post.pk, "title": "It's a post", "published_date": "2025-01-02T12:00:00Z"}
    ]


@pytest.mark.parametrize("published_in", [None, datetime.timedelta(days=1)])
def test_unpublished(client, post, published_in):
    post.published_date = published_in and timezone.now() + published_in
    post.save()

    assert "No posts yet." in client.get("/").text
    assert client.get("/posts.json").json() == []
    assert client.get(f"/posts/{post.pk}/").status_code == 404


def test_detail(client, post):
    html = client.get(reverse("post_detail", args=[post.pk])).text

    assert "<title>It&#x27;s a post</title>" in html
    assert "<p>One</p>" in html
    assert "No comments yet." in html
    assert "csrfmiddlewaretoken" in html


def test_add_comment(client, post):
    url = reverse("post_detail", args=[post.pk])
    response = client.post(url, {"author": "Grace", "text": "So <good>."})

    assert response.status_code == 302
    assert response.url == url
    assert [(m.subject, m.to) for m in mail.outbox] == [
        ("New comment on It's a post", ["ada@example.com"])
    ]

    html = client.get(url).text
    assert "<h3>Grace</h3>" in html
    assert "So &lt;good&gt;." in html
    assert "No comments yet." not in html


def test_no_email_without_an_address(client, post, ada):
    ada.email = ""
    ada.save()

    assert client.post(f"/posts/{post.pk}/", {"author": "G", "text": "Hi"}).status_code == 302
    assert Comment.objects.exists()
    assert mail.outbox == []


def test_invalid_comment(client, post):
    response = client.post(f"/posts/{post.pk}/", {"author": "Grace"})

    assert response.status_code == 200
    assert "This field is required." in response.text
    assert not Comment.objects.exists()
    assert mail.outbox == []


def test_admin(admin_client, post):
    assert "It&#x27;s a post" in admin_client.get("/admin/blog/post/").text


def test_css(client, settings, tmp_path):
    settings.STATIC_ROOT = tmp_path
    assert 'rel="stylesheet"' in client.get("/").text
