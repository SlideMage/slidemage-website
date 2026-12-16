# Plugins

Plugins add features to SlideMage. SlideMage works without any of them; install the ones you need.

## Available plugins

<!-- catalog:cards:start -->
<div class="grid cards" markdown>

-   ![](claude/icon.svg){ width="40" } **[Claude](claude/index.md)** · *Recommended*

    Claude Code as the terminal beside the editor, and the Anthropic API for SlideMage's own AI features.

    **Needs:** Claude Code installed and signed in, or an Anthropic API key  
    **Contacts:** Anthropic: api.anthropic.com and Claude Code's own connections

    Version 1.6.4 · SlideMage &gt;=1.0 · by Jürgen Fleiß

-   ![](ollama/icon.svg){ width="40" } **[Ollama](ollama/index.md)** · *Recommended*

    Local AI models through Ollama: nothing leaves your computer.

    **Needs:** Ollama installed  
    **Contacts:** The Ollama server you set (by default on this computer)

    Version 1.0.5 · SlideMage &gt;=1.3 · by Stefan Palan

-   ![](campusonline/icon.svg){ width="40" } **[CampusOnline](campusonline/index.md)**

    Course links, admin slides and session-aware rendering for CAMPUSonline courses.

    **Needs:** A CAMPUSonline course page  
    **Contacts:** The CAMPUSonline server of the linked course

    Version 1.0.5 · SlideMage &gt;=1.0 · by Jürgen Fleiß

-   ![](exam-forge/icon.svg){ width="40" } **[Exam Forge](exam-forge/index.md)**

    Exam questions linked to the material you taught, with clearly documented AI use. Review, export, assemble exams.

    **Needs:** nothing beyond SlideMage  
    **Contacts:** none, nothing leaves your computer

    Version 0.14.2 · SlideMage &gt;=1.0 · by Jürgen Fleiß

-   ![](openai-compatible/icon.svg){ width="40" } **[OpenAI-compatible](openai-compatible/index.md)**

    OpenAI, Mistral, OpenRouter, LM Studio or any other OpenAI-compatible server: your key, your model.

    **Needs:** An API key for your chosen server, unless it runs locally without one  
    **Contacts:** The OpenAI-compatible server you choose

    Version 0.9.2 · SlideMage &gt;=1.0 · by Jürgen Fleiß

-   ![](tikz-draw/icon.svg){ width="40" } **[TikZ drawing](tikz-draw/index.md)**

    Draw shapes, arrows and text on the slide preview; the slide gets plain TikZ you can edit by hand.

    **Needs:** nothing beyond SlideMage  
    **Contacts:** none, nothing leaves your computer

    Version 1.0.0 · SlideMage &gt;=1.2 · by Stefan Palan

</div>
<!-- catalog:cards:end -->

## Local or cloud AI?

All three AI plugins can be installed at the same time. The **Local | Cloud** switch in SlideMage's assistant
picks the side: Local is Ollama; Cloud is Claude or an OpenAI-compatible server, and the ▾ of the switch chooses
which of the two.

Note: The OpenAI-compatible plugin is listed as Cloud even if its server runs on your computer. In that case no
data leaves your computer, as long as the server runs the model itself and does not forward requests elsewhere.

| | Ollama | Claude | OpenAI-compatible |
|---|---|---|---|
| Runs | on your computer | in the cloud | on the server you choose |
| You need | Ollama installed and a capable computer | Claude Code, or an Anthropic API key | an API key, unless your server runs locally without one |
| Your slides | never leave your computer | are sent to Anthropic | are sent to that server, and to any model provider it routes them to |

## Installing a plugin

- **In SlideMage:** on first start, or later under **Settings → Plugins** or **Help → Plugins…**.
- **By hand:** download a plugin's `.smplugin` file, then choose **Settings → Plugins → Install from file…**.

## Writing a plugin

Anyone can write a plugin. Plugins listed here have been reviewed; [Submit a plugin](submit.md)
describes what a plugin repository needs and how the review works.
