# CampusOnline

![](icon.svg){ width="64" } Course links, admin slides and session-aware rendering for CAMPUSonline courses.

!!! info "What leaves your computer"
    This plugin contacts:

    - The CAMPUSonline server of the linked course

## Requirements

- A CAMPUSonline course page

Works with SlideMage &gt;=1.0.

## Installing

In SlideMage: **Settings → Plugins** or **Help → Plugins…**.

By hand: download [CampusOnline 1.0.5](https://github.com/SlideMage/slidemage-plugin-campusonline/releases/download/v1.0.5/campusonline-1.0.5.smplugin) (34 kB), then choose **Settings → Plugins → Install from file…**.

## About this plugin

Connects a SlideMage deck to its course on CAMPUSonline, the course management system many universities use. It
was built for the University of Graz (UGO) and works with any CAMPUSonline server whose course pages are public.

- **Course link.** Give a deck the address of its course page in the deck's settings, on the Course tab, and open
  the page from there or from the Deck menu. The link is kept in the deck's preamble as a comment
  (`%% SlideMage course URL: …`); without the plugin the deck compiles the same.
- **Admin slides.** Generate a title slide (course title, semester, lecturers) and a table of the course's
  sessions (date, time, room) from the course's public data, in the deck's language, and insert them into the
  deck.
- **Courses that are on soon.** SlideMage renders the previews of a deck in the background; a deck whose course
  has a session within the next 7 days goes first.

**Privacy.** The plugin contacts only the CAMPUSonline server of a deck's course link, and only its public,
anonymous REST interface: no login, nothing about you or your decks is sent. It fetches a course only when you open
its Course tab or Admin slides, and keeps the session dates it got then in a file in SlideMage's cache folder; the
background renders read that file and never contact the server.

## Versions

| Version | SlideMage | Released | Download |
|---|---|---|---|
| 1.0.5 | &gt;=1.0 | 2026-12-08 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-campusonline/releases/download/v1.0.5/campusonline-1.0.5.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-campusonline/releases/tag/v1.0.5) |
| 1.0.4 | &gt;=1.0 | 2026-12-06 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-campusonline/releases/download/v1.0.4/campusonline-1.0.4.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-campusonline/releases/tag/v1.0.4) |
| 1.0.3 | &gt;=1.0 | 2026-11-28 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-campusonline/releases/download/v1.0.3/campusonline-1.0.3.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-campusonline/releases/tag/v1.0.3) |
| 1.0.2 | &gt;=9.0 | 2026-11-04 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-campusonline/releases/download/v1.0.2/campusonline-1.0.2.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-campusonline/releases/tag/v1.0.2) |
| 1.0.1 | &gt;=9.0 | 2026-10-30 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-campusonline/releases/download/v1.0.1/campusonline-1.0.1.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-campusonline/releases/tag/v1.0.1) |
| 1.0.0 | &gt;=9.0 | 2026-10-29 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-campusonline/releases/download/v1.0.0/campusonline-1.0.0.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-campusonline/releases/tag/v1.0.0) |

## Changelog

### v1.0.5

*2026-12-08 · manual slides*

The manual slides ship as versions: their version line no longer ends in "+", so SlideMage's read-only manual no longer shows them as changed; build.py refuses a manual slide with a "+".

### v1.0.4

*2026-12-06 · manual slides*

The plugin brings two slides for the SlideMage manual: how to link a deck to its CAMPUSonline course and what the plugin contacts, and how to generate the admin slides. SlideMage 1.3 and later adds them to the manual while the plugin is installed and removes them when it is uninstalled; older SlideMage installs the plugin without them.

### v1.0.3

*2026-11-29 · SlideMage's spacing and SlideMage 1.0*

The lecturer list's gap comes from the theme's spacing steps instead of a fixed number; it looks the same. The plugin now states the SlideMage it needs as "&gt;=1.0", in the current numbering, instead of the numbering from before SlideMage v0.11.0; SlideMage from v1.0.1 on reads that old form as the version it names and would turn the plugin off.

### v1.0.2

*2026-11-02 · decks in any language*

A deck in a language other than German or English (SlideMage from v0.13.31 reports a French deck as fr) gets the English wording everywhere: the sessions table's headings, title and translated sessions, and the course title and semester in English where the course system has them; before, the table fell back to German and kept the German sessions.

### v1.0.1

*2026-10-30 · SlideMage names*

The course-sessions table works with SlideMage's own theme: from the SlideMage release that renamed the table environment, the admin slides use SMTable, and gothamtable with the releases before. The plugin reads the name from SlideMage's plugin API, TABLE_ENVIRONMENT, and uses gothamtable when the API does not have it.

### v1.0.0

*2026-10-29 · first release*

The CAMPUSonline features that were built into SlideMage up to 8.x, as a plugin, built on SlideMage's plugin API 1: a deck's course link, the admin slides (a title slide and a course-sessions table from the course's public data), and earlier background renders for a deck whose course has a session within 7 days.

---

Maintained by Jürgen Fleiß · License GPL-3.0-or-later · [Source](https://github.com/SlideMage/slidemage-plugin-campusonline)
