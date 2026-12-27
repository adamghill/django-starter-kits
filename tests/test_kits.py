"""What every kit has to do."""

import shutil

import pytest

from projects import KITS, ROOT, create, manage, run

IGNORE = shutil.ignore_patterns("__pycache__", ".venv", ".pytest_cache", "db.sqlite3*")


def test_kits_are_found():
    assert KITS == ["drf", "ninja", "remix"]


@pytest.mark.parametrize("kit", KITS)
def test_its_tests_pass(project_from, kit):
    assert " passed" in run("uv", "run", "pytest", cwd=project_from(kit)).stdout


@pytest.mark.parametrize("kit", KITS)
def test_project_name(project_from, kit):
    assert 'name = "mysite"' in (project_from(kit) / "pyproject.toml").read_text()


@pytest.mark.parametrize("kit", KITS)
def test_env_file(project_from, kit):
    project = project_from(kit)
    code = "from django.conf import settings; print(settings.DEBUG, settings.SECRET_KEY)"
    env_file = (
        "uv",
        "run",
        "--env-file",
        ".env",
        "python",
        "manage.py",
        "shell",
        "-v0",
        "-c",
        code,
    )
    debug, secret_key = run(*env_file, cwd=project).stdout.split(maxsplit=1)

    assert debug == "True"
    assert secret_key.strip() in (project / ".env").read_text()


@pytest.mark.parametrize("kit", KITS)
def test_demo_data(project_from, kit):
    manage(project_from(kit), "migrate")
    assert "Installed 5 object(s)" in manage(project_from(kit), "loaddata", "demo").stdout


@pytest.mark.parametrize("kit", KITS)
def test_zip(tmp_path, kit):
    source = shutil.copytree(ROOT / kit, tmp_path / "source", ignore=IGNORE)
    archive = shutil.make_archive(str(tmp_path / kit), "zip", source)
    folder = create(archive, tmp_path / "mysite")

    for name in ("manage.py", "pyproject.toml", ".gitignore", ".env", "README.md"):
        assert (folder / name).is_file(), name
    assert "mysite" in (folder / "README.md").read_text()
