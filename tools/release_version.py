"""MkDocs hook: names the newest SlideMage release on the download page.

The download links point at /releases/latest/download/<asset>, which GitHub resolves to the newest release, so the
version named here is the one those links serve when the site is built. The build reads it from the GitHub API and
fails when that is not possible, so the previous site stays up instead of one without a version.
"""
from __future__ import annotations

import json
import os
import urllib.request

API = "https://api.github.com/repos/SlideMage/SlideMage/releases/latest"
MARKER = "<!-- slidemage-release -->"
PAGE = "download.md"

_named: str | None = None


def _latest() -> str:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "slidemage-website-build"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(API, headers=headers), timeout=30) as response:
        release = json.load(response)
    tag = release["tag_name"]
    version = tag[1:] if tag[:1] in ("v", "V") and tag[1:2].isdigit() else tag
    return f"Current release: **SlideMage {version}**, released {release['published_at'][:10]}."


def on_page_markdown(markdown, page, config, files, **kwargs):
    global _named
    if page.file.src_path != PAGE or MARKER not in markdown:
        return markdown
    if _named is None:
        _named = _latest()
    return markdown.replace(MARKER, _named)
