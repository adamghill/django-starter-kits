# django-new-starter-kits

Starter kits for [django-new](https://github.com/adamghill/django-new).

Each kit is the same small blog, with posts and comments, so they are easy to compare.

| kit | what it is |
|---|---|
| [drf](docs/drf.md) | An API with Django REST framework and drf-spectacular |
| [ninja](docs/ninja.md) | An API with Django Ninja |
| [remix](docs/remix.md) | A website with dj-toml-settings, dj-lite, dj-typed-models, django-fbv, dj-angles, dj-cinch and dj-raincheck |

## Create a project

```bash
git clone https://github.com/adamghill/django-new-starter-kits
uvx django-new --starter=django-new-starter-kits/remix mysite ./mysite
```

To use another kit, replace `remix` with its name.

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
