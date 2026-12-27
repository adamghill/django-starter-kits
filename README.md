# django-starter-kits

Starter kits for Django, made for [django-new](https://github.com/adamghill/django-new).

Each kit is the same small blog, with posts and comments, so they are easy to compare.

| kit | what it is |
|---|---|
| [drf](docs/drf.md) | An API with Django REST framework and drf-spectacular |
| [ninja](docs/ninja.md) | An API with Django Ninja |
| [remix](docs/remix.md) | A website with dj-toml-settings, dj-lite, dj-typed-models, django-fbv, dj-angles, dj-cinch and dj-raincheck |

## Create a project

```bash
uvx django-new --starter=adamghill/django-starter-kits/remix mysite ./mysite
```

To use another kit, replace `remix` with its name. This needs django-new 0.8.0 or later.

The kits also work with Django's own command, which doesn't create `README.md` and `.env`:

```bash
git clone https://github.com/adamghill/django-starter-kits
mkdir mysite
uvx --from django django-admin startproject --template=django-starter-kits/remix --name=pyproject.toml mysite ./mysite
```

## Community starters

These are made by other people, and also work with `--starter`:

| starter | what it is |
|---|---|
| [wsvincent/lithium](https://github.com/wsvincent/lithium) | A website with django-allauth, Bootstrap 5, django-crispy-forms and WhiteNoise. Change `SECRET_KEY` in `settings.py` and the name in `pyproject.toml` afterwards, because they are the same in every project |
| [jefftriplett/django-startproject](https://github.com/jefftriplett/django-startproject) | Docker Compose, Postgres, Tailwind CSS, django-q2 and a justfile. Needs Python 3.14 |

```bash
uvx django-new --starter=wsvincent/lithium mysite ./mysite
```

## Add a kit

Each top-level folder with a `manage.py` is a kit. Everything in it is copied into new projects, so
its documentation goes in `docs/`. Leave out `README.md` and `.env`: django-new creates them.
Use the same blog example, with the models of the other kits.
Include a `justfile` like the other kits have, and example data in a fixture called `demo`.

`tests/test_kits.py` checks every kit. Tests for one kit go in `tests/test_<kit>.py`.

```bash
just sync
just check       # lint, then create a project from every kit and run its tests
just zip remix   # dist/remix.zip, which --starter also accepts as a path or URL
```

## License

[MIT](LICENSE)
