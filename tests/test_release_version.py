"""tools/release_version.py: the download page's version and its SlideMage Presenter links."""
import http.client
import io
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import release_version as rv  # noqa: E402

DOWNLOAD = SimpleNamespace(file=SimpleNamespace(src_path="download.md"))
BASE = "https://github.com/SlideMage/SlideMage/releases/"


def release(tag, *names, prerelease=False, draft=False, state="uploaded"):
    return {"tag_name": tag, "draft": draft, "prerelease": prerelease, "published_at": "2026-12-24T23:44:36Z",
            "assets": [{"name": n, "state": state} for n in names]}


def zips(*systems):
    return [f"SlideMagePresenter-{s}.zip" for s in systems]


@pytest.fixture
def render(monkeypatch):
    def run(releases, markdown):
        monkeypatch.setattr(rv, "_named", None)
        monkeypatch.setattr(rv, "_presenter", {})
        monkeypatch.setattr(rv, "_get", lambda url: releases[0] if url == rv.API else
                            releases if url.endswith("&page=1") else [])
        return rv.on_page_markdown(markdown, DOWNLOAD, None, None)
    return run


def link(name):
    return f"[Download]({BASE}latest/download/{name})"


def test_the_latest_release_without_presenter_is_skipped(render):
    releases = [release("v1.4.1", "SlideMage-Setup.exe"), release("v1.4.0", *zips("windows"))]
    assert render(releases, link("SlideMagePresenter-windows.zip")) == \
        f"[Download]({BASE}download/v1.4.0/SlideMagePresenter-windows.zip)"


def test_each_system_gets_the_newest_release_that_has_its_file(render):
    releases = [release("v1.4.0", *zips("windows")), release("v1.3.11", *zips("windows", "macos"))]
    text = render(releases, link("SlideMagePresenter-windows.zip") + link("SlideMagePresenter-macos.zip"))
    assert "download/v1.4.0/SlideMagePresenter-windows.zip" in text
    assert "download/v1.3.11/SlideMagePresenter-macos.zip" in text


def test_newest_goes_by_version_number_not_by_order(render):
    releases = [release("v1.3.9", *zips("linux")), release("v1.3.11", *zips("linux"))]
    assert "/v1.3.11/" in render(releases, link("SlideMagePresenter-linux.zip"))


@pytest.mark.parametrize("skipped", [{"prerelease": True}, {"draft": True}, {"state": "starter"}])
def test_betas_drafts_and_unfinished_uploads_do_not_count(render, skipped):
    releases = [release("v1.5.0", *zips("linux"), **skipped), release("v1.4.0", *zips("linux"))]
    assert "/v1.4.0/" in render(releases, link("SlideMagePresenter-linux.zip"))


def test_the_build_fails_when_no_release_has_the_file(render):
    with pytest.raises(RuntimeError, match="SlideMagePresenter-macos.zip"):
        render([release("v1.4.0", *zips("linux"))], link("SlideMagePresenter-macos.zip"))


def test_other_links_stay_and_the_version_is_named(render):
    text = render([release("v1.4.1")], rv.MARKER + link("SlideMage-Setup.exe"))
    assert "**SlideMage 1.4.1**, released 2026-12-24" in text
    assert link("SlideMage-Setup.exe") in text


def test_the_download_page_has_a_presenter_link_for_every_system():
    page = Path(__file__).resolve().parents[1] / "docs" / "download.md"
    assert set(rv.PRESENTER_LINK.findall(page.read_text(encoding="utf-8"))) == set(zips("windows", "linux", "macos"))


def test_a_connection_that_breaks_off_is_tried_again(monkeypatch):
    answers = [http.client.IncompleteRead(b""), OSError("reset"), io.BytesIO(b"[1]")]

    def urlopen(request, timeout):
        answer = answers.pop(0)
        if isinstance(answer, Exception):
            raise answer
        return answer
    monkeypatch.setattr(rv.urllib.request, "urlopen", urlopen)
    monkeypatch.setattr(rv.time, "sleep", lambda seconds: None)
    assert rv._get(rv.API) == [1]
