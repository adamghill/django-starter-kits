import pytest

from projects import manage


@pytest.fixture
def project(project_from):
    project = project_from("remix")
    manage(project, "migrate")
    return project


def test_production_needs_a_secret_key(project):
    result = manage(project, "check", "--deploy", check=False, ENVIRONMENT="production")

    assert result.returncode != 0
    assert "SECRET_KEY" in result.stderr


def test_production_combines_css(project):
    code = (
        "from django.test import Client; "
        "print(Client(headers={'host': 'example.com'}).get('/').text)"
    )
    env = {"ENVIRONMENT": "production", "SECRET_KEY": "x" * 60}
    manage(project, "collectstatic", "--no-input", **env)
    html = manage(project, "shell", "-v0", "-c", code, **env).stdout

    assert html.count('rel="stylesheet"') == 1
    assert "/static/CACHE/css/" in html
