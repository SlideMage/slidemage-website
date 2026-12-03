"""needs_tex and needs_programs in the catalogue: checked as the app checks them, copied from the newest release
into the entry, and shown on the plugin and citation pages."""
import io
import sys
import zipfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build_catalogue as bc  # noqa: E402
import citation_pages  # noqa: E402
import plugin_pages  # noqa: E402
from test_build_catalogue import HELLO, FakeGitHub, catalogue, registry, smplugin  # noqa: E402
from test_build_catalogue_citations import CITATION, citations, release, smcite  # noqa: E402
from test_build_catalogue_citations import site  # noqa: E402,F401 -- the fixture
from test_build_catalogue_themes import smtheme  # noqa: E402

CHICAGO = ('needs_tex = [{file = "biblatex-chicago.sty", package = "biblatex-chicago", '
           'debian = "texlive-bibtex-extra", fedora = "texlive-biblatex-chicago"}]\n')


def with_lines(data: bytes, member: str, text: str) -> bytes:
    """The package with `text` appended to its manifest (TOML inline tables, which the helpers' JSON cannot write)."""
    source, out = zipfile.ZipFile(io.BytesIO(data)), io.BytesIO()
    with zipfile.ZipFile(out, "w") as archive:
        for info in source.infolist():
            content = source.read(info.filename)
            archive.writestr(info, content + text.encode() if info.filename == member else content)
    return out.getvalue()


def test_a_citation_format_s_needs_reach_its_entry_and_page(site):
    gh = FakeGitHub()
    release(gh, with_lines(smcite(), "citation.toml", CHICAGO))
    registry(site, CITATION)
    assert bc.main([], gh) == 0
    entry = citations(site)[0]
    assert entry["needs_tex"] == [{"file": "biblatex-chicago.sty", "package": "biblatex-chicago",
                                   "debian": "texlive-bibtex-extra", "fedora": "texlive-biblatex-chicago"}]
    assert bc.validate(catalogue(site)) == []
    page = citation_pages.page(entry, {"tag": "v1.0.0", "readme": "", "changelog": ""}, "o/ieee")
    assert "## Requirements" in page and "`biblatex-chicago`" in page


def test_without_needs_an_entry_has_no_needs_keys(site):
    gh = FakeGitHub()
    release(gh, smcite())
    registry(site, CITATION)
    assert bc.main([], gh) == 0
    entry = citations(site)[0]
    assert "needs_tex" not in entry and "needs_programs" not in entry
    page = citation_pages.page(entry, {"tag": "v1.0.0", "readme": "", "changelog": ""}, "o/ieee")
    assert "## Requirements" not in page


def test_a_plugin_s_tex_packages_and_programs_reach_its_entry_and_page(site):
    gh = FakeGitHub()
    gh.release("o/hello", "v0.1.0", {"hello-0.1.0.smplugin": with_lines(
        smplugin(), "plugin.toml", 'needs_programs = ["pandoc"]\nneeds_tex = [{file = "x.sty", package = "x", '
                                   'optional = true}]\n')})
    registry(site, HELLO)
    assert bc.main([], gh) == 0
    entry = catalogue(site)["plugins"][0]
    assert entry["needs_programs"] == ["pandoc"]
    assert entry["needs_tex"] == [{"file": "x.sty", "package": "x", "optional": True}]
    assert bc.validate(catalogue(site)) == []
    lines = plugin_pages.tex_needs(entry)
    assert any("`x`" in line for line in lines) and any("`pandoc`" in line for line in lines)


@pytest.mark.parametrize("text", [
    'needs_tex = "biblatex-chicago"\n',                                      # not a list
    'needs_tex = [{file = "biblatex-chicago.sty"}]\n',                       # no CTAN name
    'needs_tex = [{file = "no extension", package = "x"}]\n',
    'needs_tex = [{file = "x.sty", package = "X Y"}]\n',                     # not a package name
    'needs_tex = [{file = "x.sty", package = "x", debian = "rm -rf"}]\n',
    'needs_tex = [{file = "x.sty", package = "x", optional = "yes"}]\n',
    'needs_programs = ["pandoc"]\n',                                         # TeX code cannot start a program
])
def test_needs_the_app_would_refuse_refuse_a_citation_format(site, text):
    gh = FakeGitHub()
    release(gh, with_lines(smcite(), "citation.toml", text))
    registry(site, CITATION)
    assert bc.main([], gh) == 0
    assert citations(site) == []


def test_a_theme_with_needs_programs_is_refused_and_one_with_needs_tex_is_not():
    with_programs = with_lines(smtheme(), "theme.toml", 'needs_programs = ["pandoc"]\n')
    _, problems = bc.inspect_theme(with_programs, "uni-graz", "1.0.0")
    assert any("needs_programs belongs to plugin.toml" in problem for problem in problems)
    carlito = 'needs_tex = [{file = "Carlito-Regular.ttf", package = "carlito"}]\n'
    manifest, problems = bc.inspect_theme(with_lines(smtheme(), "theme.toml", carlito), "uni-graz", "1.0.0")
    assert problems == [] and bc.needs_fields(manifest) == {"needs_tex": [{"file": "Carlito-Regular.ttf",
                                                                          "package": "carlito"}]}


def test_a_plugin_with_bad_program_names_is_refused():
    data = with_lines(smplugin(), "plugin.toml", 'needs_programs = ["pandoc; rm -rf /"]\n')
    _, problems = bc.inspect_asset(data, "hello", "0.1.0")
    assert any("needs_programs" in problem for problem in problems)
