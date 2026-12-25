"""MkDocs hook: names the newest SlideMage release on the download page.

The download links point at /releases/latest/download/<asset>, which GitHub resolves to the newest release, so the
version named here is the one those links serve when the site is built. The build reads it from the GitHub API and
fails when that is not possible, so the previous site stays up instead of one without a version.

SlideMage Presenter is attached only to releases that change it, so /releases/latest/download/SlideMagePresenter-<os>.zip
is often missing. The hook points each of those links at the newest release that has that file (betas and withdrawn
releases, which are pre-releases, are left out), and also fails when there is none.
"""
from __future__ import annotations

import http.client
import json
import os
import re
import time
import urllib.request

RELEASES = "https://api.github.com/repos/SlideMage/SlideMage/releases"
API = RELEASES + "/latest"
TRIES = 3
MARKER = "<!-- slidemage-release -->"
PAGE = "download.md"

PRESENTER_LINK = re.compile(r"/releases/latest/download/(SlideMagePresenter-[\w.-]+\.zip)")

_named: str | None = None
_presenter: dict[str, str] = {}   # file name -> tag of the release its link points at


def _get(url: str):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "slidemage-website-build"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    for attempt in range(1, TRIES + 1):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
                return json.load(response)
        except (OSError, http.client.HTTPException):   # a connection that broke off, or a server error
            if attempt == TRIES:
                raise
            time.sleep(2 * attempt)


def _latest() -> str:
    release = _get(API)
    tag = release["tag_name"]
    version = tag[1:] if tag[:1] in ("v", "V") and tag[1:2].isdigit() else tag
    return f"Current release: **SlideMage {version}**, released {release['published_at'][:10]}."


def _version(tag: str) -> tuple[int, ...]:
    return tuple(int(n) for n in re.findall(r"\d+", tag))


def _newest_with(names: set[str]) -> dict[str, str]:
    """For each file name, the tag of the newest regular release that has it."""
    found: dict[str, str] = {}
    page = 1
    while names - found.keys():
        releases = _get(f"{RELEASES}?per_page=30&page={page}")
        if not releases:
            raise RuntimeError(f"no SlideMage release has {', '.join(sorted(names - found.keys()))}")
        regular = [r for r in releases if not r["draft"] and not r["prerelease"]]
        for release in sorted(regular, key=lambda r: _version(r["tag_name"]), reverse=True):
            for asset in release["assets"]:
                if asset["name"] in names and asset["state"] == "uploaded":
                    found.setdefault(asset["name"], release["tag_name"])
        page += 1
    return found


def on_page_markdown(markdown, page, config, files, **kwargs):
    global _named
    if page.file.src_path != PAGE:
        return markdown
    if MARKER in markdown:
        if _named is None:
            _named = _latest()
        markdown = markdown.replace(MARKER, _named)
    missing = set(PRESENTER_LINK.findall(markdown)) - _presenter.keys()
    if missing:
        _presenter.update(_newest_with(missing))
    return PRESENTER_LINK.sub(lambda m: f"/releases/download/{_presenter[m[1]]}/{m[1]}", markdown)
