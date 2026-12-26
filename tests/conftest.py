from functools import cache

import pytest

from projects import ROOT, create, run


@pytest.fixture(scope="session")
def project_from(tmp_path_factory):
    """Return a function that creates one project per kit, shared by all tests."""

    @cache
    def project_from(kit):
        folder = create(ROOT / kit, tmp_path_factory.mktemp(kit) / "mysite")
        run("uv", "sync", cwd=folder)
        return folder

    return project_from
