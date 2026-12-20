# Reel Atlas

A customizable Codex agent for turning video references into a shot list and timed edit. It works with your own material and runs inside Codex. The Python helpers run independently.

## Try the example

Fork or clone this repository. Open it in Codex and ask:

> Use the reel_atlas agent. Read examples/References and examples/selects.json. Plan a 3.5-second vertical edit. Tell me where to put the cut and which sound should carry across it.

The edit should cut at 1.5 seconds and leave out the rejected take. The example is fictional.

## Make it yours

Copy `.codex/agents/reel-atlas.toml` into the same relative path in your project, or into `~/.codex/agents/` for a personal installation. Keep any existing agent under a different name. Start a fresh session. Edit the instructions to set your language, preferred tools and reference folder. Other assistants can use the instructions as a plain prompt.

Use one Markdown file per reference under `References/<technique>/`. Include an ID, source, what you saw, the intended effect and one limitation. Keep personal files out of public forks. This repo contains no account integrations or media downloader.

## Local tools

Python 3.9+ is enough for search, link formatting and cuts. Proxy generation also needs FFmpeg on PATH.

```sh
python3 atlas.py find examples wheel
python3 atlas.py cut examples/selects.json preview
python3 atlas.py proxy source.mov review.mp4
python3 atlas.py drive 'https://drive.google.com/file/d/EXAMPLE/view'
```

Cut accepts ordered, non-overlapping segments in seconds on one source timeline. It writes a new folder with a CSV cut list and SRT captions timed to the kept segments. It does not render footage. Use a fresh output folder per run. The Drive command formats a file link locally. It cannot grant access or guarantee a download.

You may use, copy, modify and redistribute this agent and its helper code, including in your own workspace.
