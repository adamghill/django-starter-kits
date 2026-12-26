# remix

A small blog with seven libraries already set up. To compare them with stock Django, see
[record-shop](https://github.com/adamghill/record-shop), which has a similar app written both ways.

| | library | where to look |
|---|---|---|
| Settings | [dj-toml-settings](https://github.com/adamghill/dj-toml-settings) | `django.toml` |
| Database | [dj-lite](https://github.com/adamghill/dj-lite) | `django.toml` |
| Models | [dj-typed-models](https://github.com/adamghill/dj-typed-models) (experimental) | `blog/models.py` |
| Views | [django-fbv](https://django-fbv.adamghill.com) | `blog/views.py` |
| Templates | [dj-angles](https://dj-angles.adamghill.com) | `blog/templates/` |
| CSS | [dj-cinch](https://github.com/adamghill/dj-cinch) | `blog/templates/blog/base.html` |
| Tasks | [dj-raincheck](https://github.com/adamghill/dj-raincheck) | `blog/emails.py` |

It needs Python 3.12 or later, and uses Django 6.1.

```bash
just demo    # create the database and load a few posts
just serve
just test
```

Without [just](https://just.systems/), run the commands in the project's `justfile` yourself.

## Make it yours

- Change `name` in `pyproject.toml`. django-new only fills in names in `.py` files, so it's always
  `remix`. For the same reason, django-new's `--python` and `--django` options have no effect.
- `blog` is an example app. Build on it, or replace it: remove the folder and
  `tests/test_blog.py`, then its lines in `django.toml` and `config/urls.py`.
- Before you deploy, set `ENVIRONMENT=production` and `SECRET_KEY`, and list your domain in
  `[tool.django.envs.production]`. Run `manage.py collectstatic` and serve `staticfiles/`, including
  the combined CSS that dj-cinch writes to `staticfiles/CACHE/`.
- dj-raincheck doesn't store its work, so an email is lost if the process stops first. Use a task
  queue for anything that has to happen.
