#!/usr/bin/env python3
"""Read the MotionSites publishable key at run time instead of storing it in the repository."""

from __future__ import annotations

import os
import re

import httpx

SITE = "https://motionsites.ai"
ENV_NAME = "MOTIONSITES_PUBLISHABLE_KEY"
KEY_PATTERN = re.compile(r"sb_publishable_[A-Za-z0-9_-]{16,}")


async def load_key(client: httpx.AsyncClient) -> str:
    """Environment variable first, else the key the live site ships in its browser bundle."""
    from_env = os.environ.get(ENV_NAME)
    if from_env:
        return from_env
    page = await client.get(f"{SITE}/")
    page.raise_for_status()
    entry = re.search(r'src="(/assets/index-[\w-]+\.js)"', page.text)
    chunk = None
    if entry:
        bundle = await client.get(f"{SITE}{entry.group(1)}")
        bundle.raise_for_status()
        chunk = re.search(r"[\"']\./(client-[\w-]+\.js)[\"']", bundle.text)
    found = None
    if chunk:
        code = await client.get(f"{SITE}/assets/{chunk.group(1)}")
        code.raise_for_status()
        found = KEY_PATTERN.search(code.text)
    if not found:
        raise RuntimeError(f"MotionSites publishable key not found on {SITE}; set {ENV_NAME}")
    return found.group(0)


def api_headers(key: str, user_agent: str | None = None) -> dict:
    headers = {"apikey": key, "Authorization": f"Bearer {key}"}
    if user_agent:
        headers["User-Agent"] = user_agent
    return headers
