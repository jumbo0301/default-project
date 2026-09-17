"""Sample tests for the scaffold."""

from __future__ import annotations

import os

from default_project import __version__
from default_project.config import settings
from default_project.main import main


def test_version() -> None:
    assert __version__ == "0.1.0"


def test_settings_defaults() -> None:
    os.environ.pop("APP_ENV", None)
    assert settings.app_env == "development"


def test_main_returns_zero() -> None:
    assert main() == 0
