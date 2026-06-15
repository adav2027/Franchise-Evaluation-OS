"""Franchise brand slug helpers."""

from __future__ import annotations

import re


def slugify(name: str) -> str:
    text = name.lower().strip()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")
