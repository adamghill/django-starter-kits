# drf

An API with [Django REST framework](https://www.django-rest-framework.org), documented by
[drf-spectacular](https://drf-spectacular.readthedocs.io).

It needs Python 3.12 or later, and uses Django 6.1.

```bash
just demo    # create the database and load a few posts
uv run --env-file .env python manage.py createsuperuser
just serve
just test
```

Without [just](https://just.systems/), run the commands in the project's `justfile` yourself.

`/` goes to the interactive docs. Anyone can read published posts. Logged in users can write posts
and comments, but only change their own posts, and only they see their own drafts. Log in at `/admin/`
first to try those endpoints.

## Where to look

| | |
|---|---|
| Endpoints | `blog/views.py`, `blog/urls.py` |
| Validation and output | `blog/serializers.py` |
| Permissions | `blog/permissions.py`, `REST_FRAMEWORK` in `config/settings.py` |
| Docs and schema | `/api/docs/`, `/api/schema/` |

The docs page loads Swagger UI from a CDN.

## Make it yours

- `pyproject.toml` sets the Python and Django versions, so django-new's `--python` and `--django`
  options have no effect.
- `blog` is an example app. Build on it, or replace it: remove the folder and `tests/test_blog.py`,
  then its lines in `config/`.
- Logging in uses Django's sessions, which suits a frontend on the same domain. For other clients,
  add [token authentication](https://www.django-rest-framework.org/api-guide/authentication/).
- To call the API from a browser on another domain, add
  [django-cors-headers](https://github.com/adamchainz/django-cors-headers).
- Before you deploy, set `SECRET_KEY`, `DEBUG=False` and `ALLOWED_HOSTS`.
