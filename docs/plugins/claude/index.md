# Claude

![](icon.svg){ width="64" } Claude Code as the terminal beside the editor, and the Anthropic API for SlideMage's own AI features.

!!! info "What leaves your computer"
    This plugin contacts:

    - Anthropic: api.anthropic.com and Claude Code's own connections

## Requirements

- Claude Code installed and signed in, or an Anthropic API key

Works with SlideMage &gt;=1.0.

## Installing

In SlideMage: **Settings → Plugins** or **Help → Plugins…**.

By hand: download [Claude 1.6.4](https://github.com/SlideMage/slidemage-plugin-claude/releases/download/v1.6.4/claude-1.6.4.smplugin) (58 kB), then choose **Settings → Plugins → Install from file…**.

## About this plugin

Claude in SlideMage, in two ways. You choose which one SlideMage uses, and can switch at any time.

- **Claude Code, in a terminal.** SlideMage opens Claude Code, Anthropic's coding assistant, in a terminal beside the editor and connects it to
  the open deck. Claude Code reads and edits your slides with SlideMage's own tools, and stays inside what you are looking at: the
  **Slide / Deck** switch above the terminal says how far a request may reach. Parts of a slide that are protected (SlideMage's protected
  regions) are refused, whatever Claude Code tries. The terminal is the only thing this way does: SlideMage starts no hidden Claude Code runs
  of its own. Ask Claude there for what you need, for example "fix the LaTeX errors on this slide"; the task buttons type their prompts there
  (see below). AI requests of SlideMage's other features need the Anthropic API or a Local model, and say so on this route.
- **The Anthropic API.** SlideMage talks to Anthropic directly with your API key, with no Claude Code installed. The chat is SlideMage's own, with
  the same tools; the task buttons and other features that send a text to a model run on it. It needs nothing but the Python standard library.

**Task buttons on Claude Code.** The task buttons of a slide (translate, update a translation, fix LaTeX, proofread, make concise, better
title, speaker note, make readable, rewrite and proofread a selection) and of a deck (translate missing slides, update outdated translations, fix
LaTeX errors, summarize) type a ready prompt into Claude Code's input box. You read it, change it if you like, and send it with Enter yourself:
SlideMage never sends it, and one click is one prompt. A button for a deck is one prompt for the whole deck, which names the deck and what
to do, not a list of slides. If Claude Code is busy or its input box holds text, SlideMage says so and types nothing. Describing images and
translating their descriptions need the Anthropic API or a Local model.

**What leaves your computer.** With either way, the text of the slides you work on, the files and images your requests refer to, and
what you type go to Anthropic (`api.anthropic.com`). Claude Code makes its own further connections, as Anthropic describes for it; SlideMage does not
control them. The plugin sends nothing anywhere else. Your API key is kept in the system's keychain or in a file only you can read, never in a deck. SlideMage starts Claude Code as you
would yourself: with your environment, so an `ANTHROPIC_API_KEY` or `ANTHROPIC_AUTH_TOKEN` there, or `CLAUDE_CODE_USE_BEDROCK`,
`CLAUDE_CODE_USE_VERTEX` or `CLAUDE_CODE_USE_FOUNDRY`, reaches Claude Code and decides how it signs in. The key saved in the plugin is not
given to Claude Code.

**What you need.** Either Claude Code, installed and signed in (Anthropic account with a subscription or API credit), or an Anthropic API key.
SlideMage 9.1 or later.

## Versions

| Version | SlideMage | Released | Download |
|---|---|---|---|
| 1.6.4 | &gt;=1.0 | 2026-12-14 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-claude/releases/download/v1.6.4/claude-1.6.4.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-claude/releases/tag/v1.6.4) |
| 1.6.3 | &gt;=1.0 | 2026-12-08 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-claude/releases/download/v1.6.3/claude-1.6.3.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-claude/releases/tag/v1.6.3) |
| 1.6.2 | &gt;=1.0 | 2026-12-06 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-claude/releases/download/v1.6.2/claude-1.6.2.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-claude/releases/tag/v1.6.2) |
| 1.6.1 | &gt;=1.0 | 2026-12-06 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-claude/releases/download/v1.6.1/claude-1.6.1.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-claude/releases/tag/v1.6.1) |
| 1.6.0 | &gt;=1.0 | 2026-12-03 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-claude/releases/download/v1.6.0/claude-1.6.0.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-claude/releases/tag/v1.6.0) |
| 1.2.1 | &gt;=0.13.31 | 2026-11-07 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-claude/releases/download/v1.2.1/claude-1.2.1.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-claude/releases/tag/v1.2.1) |
| 1.2.0 | &gt;=0.13.31 | 2026-11-03 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-claude/releases/download/v1.2.0/claude-1.2.0.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-claude/releases/tag/v1.2.0) |
| 1.0.3 | &gt;=9.1 | 2026-10-30 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-claude/releases/download/v1.0.3/claude-1.0.3.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-claude/releases/tag/v1.0.3) |
| 1.0.2 | &gt;=9.1 | 2026-10-30 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-claude/releases/download/v1.0.2/claude-1.0.2.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-claude/releases/tag/v1.0.2) |
| 1.0.1 | &gt;=9.1 | 2026-10-29 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-claude/releases/download/v1.0.1/claude-1.0.1.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-claude/releases/tag/v1.0.1) |
| 1.0.0 | &gt;=9.1 | 2026-10-29 | [.smplugin](https://github.com/SlideMage/slidemage-plugin-claude/releases/download/v1.0.0/claude-1.0.0.smplugin) · [notes](https://github.com/SlideMage/slidemage-plugin-claude/releases/tag/v1.0.0) |

## Changelog

### v1.6.4

*2026-12-11 · system libraries for Claude Code on Linux*

In a packaged SlideMage on Linux, Claude Code and the programs it starts use the system's libraries again, not the ones bundled with SlideMage. Before, a hook that runs node (such as the Codex plugin's Stop hook) failed with "version `OPENSSL_3.4.0' not found", because node loaded SlideMage's older libcrypto.

### v1.6.3

*2026-12-08 · manual slides*

The manual slides ship as versions: their version line no longer ends in "+", so SlideMage's read-only manual no longer shows them as changed; build.py refuses a manual slide with a "+".

### v1.6.2

*2026-12-06 · manual slides*

The plugin brings three slides for the SlideMage manual: the two ways to use Claude (Claude Code in a terminal, or the Anthropic API) and what leaves your computer, how to set them up, and how to work with Claude Code in the assistant panel. SlideMage 1.3 and later adds them to the manual while the plugin is installed and removes them when it is uninstalled; older SlideMage installs the plugin without them.

### v1.6.1

*2026-12-06 · the manual is read-only*

Claude Code in the SlideMage panel may no longer change the slides or the deck of the SlideMage manual, which SlideMage keeps up to date: the hook refuses such an edit with the reason SlideMage gives, as SlideMage's own editors do. This needs SlideMage 1.3; with an older SlideMage nothing changes.

### v1.6.0

*2026-11-25 · a changed image marks its slides for review, with the SlideMage release that offers media\_snapshot*

The hook also runs around Claude Code's Bash commands: it keeps the project's image files before a command and, after it, marks for review the live slides that include an image the command added, replaced or removed (HookContext.media_snapshot and mark_media_changes). Before, a slide was marked only when Claude edited its text, so a replaced image file went unnoticed. A SlideMage without those methods behaves as before. A command that fails after changing an image counts too (Claude Code's PostToolUseFailure event is registered for Bash). The hook now runs twice per Bash command, a short directory scan each time.

### v1.5.1

*2026-11-25 · no Claude Code tips in the panel*

Claude Code in the SlideMage panel no longer shows its rotating "Tip:" lines under the spinner, which wrapped over several lines in the narrow panel. The setting applies to the SlideMage session only; Claude Code in other terminals is unchanged.

### v1.5.0

*2026-11-13 · every task button types its prompt for Claude Code, with SlideMage v0.16.36*

On Cloud · Claude Code the task buttons of a slide (translate, update translation, fix LaTeX, proofread, make concise, better title, speaker note, make readable, rewrite and proofread selection) and of a deck (translate missing slides, update outdated translations, fix LaTeX errors, summarize) type a ready prompt into Claude Code's input box, one line that names the slide or the deck and the tools to use; you read it and press Enter, SlideMage never sends it. A deck button is one prompt for the whole deck. Translation prompts say "read_guide translation" (the project's form of address and glossary). The image tasks still need Cloud · Anthropic API or Local. Needs SlideMage v0.16.36.

### v1.4.0

*2026-11-13 · Translate types its prompt for Claude Code, with SlideMage v0.16.34*

On Cloud · Claude Code the Translate button types a ready prompt into Claude Code's input box (the slide as an @path, the language, and how to translate with add_slide and modify_slide); you read it and press Enter, SlideMage never sends it. If Claude Code is busy or its input box holds text, SlideMage says so and types nothing.

### v1.3.0

*2026-11-13 · Claude Code is the terminal only*

SlideMage no longer starts hidden `claude -p` runs: on Cloud · Claude Code the conversation is the terminal, where you ask Claude for fixes, translations and image descriptions, and the task buttons and AI requests say so and need Cloud · Anthropic API or Local. Claude translates slides itself instead of calling translate_slide. Claude Code now gets your environment as you set it, including ANTHROPIC_API_KEY, ANTHROPIC_AUTH_TOKEN and the Bedrock, Vertex and Foundry switches (CLAUDE_CODE_USE_*), so it signs in the way you chose; the plugin's own stored API key stays with the Anthropic API route.

### v1.2.2

*2026-11-07 · SlideMage's theme values, with SlideMage v0.14.36*

The Claude Code view reads its link color from theme().info instead of the deprecated theme_color("info"), and its gaps and the setup card's padding from the theme's spacing steps (the card's padding is 12 px like SlideMage's cards, was 14). Requires SlideMage v0.14.36.

### v1.2.1

*2026-11-06 · protected parts as SlideMage defines them*

The hook and Claude Code's instructions name the protected parts of a slide as the running SlideMage applies them. From SlideMage v0.14.25 those are the '%%' lines at the top of a slide and its \setSlideVersion line, and the ordinary '%' notes at the top (sources, the user's instructions) are editable; an older SlideMage protects the whole comment block there. The plugin reads which rule applies from plugin_api.protected_spans. Overlay blocks (\vbox to 0pt&#123;...&#125;) are no longer named as protected: SlideMage stopped protecting them in v9.4.0, but the message and the instructions still said so, and Claude Code avoided editing them. The hook no longer refuses an edit because the protected lines stopped being the first thing in the file, so deleting a note above them is allowed.

### v1.2.0

*2026-11-02 · any language of the project, with SlideMage v0.13.31*

Claude Code translates image descriptions into the language SlideMage asks for, not only German: ClaudeTranslationBackend has a target_lang (German by default), the prompt is the one configured for English to that language, the answer schema has short, long and takeaway, and the result says its language. Requires SlideMage v0.13.31, whose image descriptions are per language.

### v1.1.0

*2026-10-30 · isolated chat requests*

Claude Code can answer one self-contained ai.chat request on the chosen model and effort, with tools, inherited MCP servers and settings disabled. Replies accept free text or JSON without task validation, report CLI truncation signals, and abort ends the process. The assistant conversation stays in the terminal.

### v1.0.3

*2026-10-30 · SlideMage names*

The hook finds the project with every SlideMage version: Claude Code gets the project folder as SLIDEMAGE_PROJECT, which SlideMage reads from v10 on, and as SLIDEMASTER_PROJECT for the versions before. The tests name the project variable through SlideMage and the bibliography SlideMage.bib.

### v1.0.2

*2026-10-30 · hook on Windows*

Claude Code no longer reports a failed UserPromptSubmit hook on Windows: the hook command now uses forward slashes in paths and double quotes, so Git Bash, which Claude Code runs it through, finds SlideMage.exe.

### v1.0.1

*2026-10-29 · website icon*

The plugin has its own icon on the SlideMage website and in the plugin list, a cloud with an AI sparkle; the plugin itself is unchanged.

### v1.0.0

*2026-10-29 · first release*

Claude Code and the Anthropic API as SlideMage's cloud AI, as a plugin; they were part of SlideMage up to v9.0.

---

Maintained by Jürgen Fleiß · License GPL-3.0-or-later · [Source](https://github.com/SlideMage/slidemage-plugin-claude)
