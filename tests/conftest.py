from __future__ import annotations

import os
import subprocess
import sys
import warnings
from functools import partial
from pathlib import Path
from typing import TYPE_CHECKING, Any

import copier
import pytest
import yaml

from copier_project.__main__ import setup_env
from tests.template.utils import StructureTest, template
from tests.utils import DisallowCallable

if TYPE_CHECKING:
    from collections.abc import Callable, Iterator

DEFAULT_DATA: dict[str, Any] = {
    "project_name": "PKFire",
    "project_description": "Onett Little League",
    "user_name": "Ness",
    "user_email": "ness@onett.example.com",
    "github_user": "ness",
    "copyright_holder": "Ness",
    "copyright_year": "1995",
    "copyright_license": "MIT",
}


@pytest.fixture(scope="session", autouse=True)
def ensure_env() -> None:
    setup_env()


@pytest.fixture(scope="session", autouse=True)
def subprocess_tmp(tmp_path_factory: pytest.TempPathFactory) -> Iterator[None]:
    with pytest.MonkeyPatch.context() as mp:
        mp.setenv("TMPDIR", str(tmp_path_factory.mktemp("tmp")))
        yield


@pytest.fixture(scope="session", autouse=True)
def git_config(tmp_path_factory: pytest.TempPathFactory) -> Iterator[None]:
    gitconfig = tmp_path_factory.mktemp("git") / "gitconfig"
    gitconfig.write_text(
        "[init]\n"
        "\tdefaultBranch = main\n"
        "[user]\n"
        "\tname = Ness\n"
        "\temail = ness@onett.example.com\n"
    )
    with pytest.MonkeyPatch.context() as mp:
        for key in list(os.environ):
            if key.startswith("GIT_CONFIG"):
                mp.delenv(key)
        mp.setenv("GIT_CONFIG_GLOBAL", str(gitconfig))
        mp.setenv("GIT_CONFIG_NOSYSTEM", "1")
        yield


@pytest.fixture(scope="session", autouse=True)
def uv_env(disallow_subprocess: DisallowCallable) -> Iterator[None]:
    def _uv_dir(name: str) -> Path:
        with disallow_subprocess.pause():
            return Path(
                subprocess.run(  # noqa: S603
                    ["uv", name, "dir"],
                    capture_output=True,
                    check=True,
                    text=True,
                ).stdout.strip()
            )

    with pytest.MonkeyPatch.context() as mp:
        mp.setenv(
            "UV_PYTHON", f"{sys.version_info.major}.{sys.version_info.minor}"
        )
        mp.delenv("UV_FROZEN", raising=False)
        mp.delenv("UV_LOCKED", raising=False)
        mp.setenv("UV_CACHE_DIR", str(_uv_dir("cache")))
        mp.setenv("UV_PYTHON_INSTALL_DIR", str(_uv_dir("python")))
        yield


@pytest.fixture(scope="session", autouse=True)
def disallow_subprocess(
    request: pytest.FixtureRequest,
) -> Iterator[DisallowCallable]:
    with DisallowCallable(request, subprocess.Popen, "__init__")() as mock:
        yield mock


@pytest.fixture(scope="session")
def allow_subprocess(disallow_subprocess: DisallowCallable) -> Iterator[None]:
    with disallow_subprocess.pause():
        yield


@pytest.fixture(scope="session")
def base_render_template(
    disallow_subprocess: DisallowCallable,
) -> Callable[..., Path]:
    def _render(
        *,
        tmp_path: Path,
        vcs_ref: str = "HEAD",
        previous_answers: dict[str, Any] | None = None,
        **kwargs: Any,
    ) -> Path:
        worktree = tmp_path / "project"
        if previous_answers is not None:
            worktree.mkdir(parents=True, exist_ok=True)
            (worktree / ".copier-answers.yml").write_text(
                yaml.safe_dump(previous_answers)
            )
        data = {
            k: v
            for k, v in {**DEFAULT_DATA, **(kwargs or {})}.items()
            if v is not None
        }
        if data.get("project_visibility") == "private":
            data.pop("github_user", None)
        with warnings.catch_warnings():
            warnings.filterwarnings(
                "ignore",
                category=copier.errors.DirtyLocalWarning,
            )
            with disallow_subprocess.pause():
                copier.run_copy(
                    src_path=str(template.dir),
                    dst_path=str(worktree),
                    data=data,
                    vcs_ref=vcs_ref,
                    defaults=True,
                    overwrite=True,
                    unsafe=False,
                )
        return worktree

    return _render


@pytest.fixture(scope="session")
def template_variant() -> str:
    raise NotImplementedError


@pytest.fixture(scope="module")
def template_args(template_variant: str) -> dict[str, str] | None:
    return {"template_variant": template_variant}


@pytest.fixture
def render_template(
    base_render_template: Callable[..., Path],
    template_args: dict[str, str] | None,
    tmp_path: Path,
) -> Callable[..., Path]:
    return partial(
        base_render_template, tmp_path=tmp_path, **(template_args or {})
    )


@pytest.fixture
def structure_test(
    render_template: Callable[..., Path],
) -> StructureTest:
    return StructureTest(render_template=render_template)
