"""Create projects with django-new and run commands in them."""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
# Every top-level folder with a manage.py is a kit
KITS = sorted(path.parent.name for path in ROOT.glob("*/manage.py"))


def run(*args, cwd, check=True, **env):
    # The project has its own .venv and settings
    skip = ("VIRTUAL_ENV", "DJANGO_SETTINGS_MODULE", "ENVIRONMENT", "SECRET_KEY", "DEBUG")
    clean = {k: v for k, v in os.environ.items() if k not in skip}
    result = subprocess.run(args, cwd=cwd, env=clean | env, capture_output=True, text=True)
    if check:
        assert result.returncode == 0, result.stdout + result.stderr
    return result


def create(starter, folder):
    django_new = Path(sys.executable).parent / "django-new"
    run(str(django_new), f"--starter={starter}", "mysite", str(folder), cwd=folder.parent)
    return folder


def manage(project, *args, **kwargs):
    return run("uv", "run", "python", "manage.py", *args, cwd=project, **kwargs)
