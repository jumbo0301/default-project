"""CLI entry point."""

from __future__ import annotations

import logging
import sys

from default_project.config import settings


def main() -> int:
    logging.basicConfig(level=settings.log_level, format="%(levelname)s %(message)s")
    logging.info("Starting %s (%s env)", settings.app_name, settings.app_env)
    return 0


if __name__ == "__main__":
    sys.exit(main())
