from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any

import yaml

ROOT_DIR = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT_DIR / "config.yaml"


@lru_cache(maxsize=1)
def load_config() -> dict[str, Any]:
    if not CONFIG_PATH.exists():
        raise FileNotFoundError(f"Config not found: {CONFIG_PATH}")
    with CONFIG_PATH.open(encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def get_path(key: str) -> Path:
    config = load_config()
    return ROOT_DIR / config["paths"][key]


def get_race_meta() -> dict[str, Any]:
    return load_config()["race"]


def get_analytics_config() -> dict[str, Any]:
    return load_config()["analytics"]
