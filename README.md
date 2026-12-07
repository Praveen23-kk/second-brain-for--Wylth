# Wylth Second Brain

A small second brain built in Claude Code, following Nate Herk's method. Its one job is making short-form content about [Wylth](https://www.wylth.com) for mutual fund distributors. The first thing it was used for is a 30–45 second reel that opens with Kallaway's three hooks.

It is a folder of markdown files. There is no app and nothing to install.

**See it in 3D:** https://praveen23-kk.github.io/second-brain-for--Wylth/

[![The second brain as a 3D map: turning, then opening a file to see what it links to](assets/brain-3d-demo.gif)](https://praveen23-kk.github.io/second-brain-for--Wylth/)

*Every dot is a file and every line is a link between two files. Click the picture to open the live view, or watch the [full 47-second walkthrough](assets/brain-3d-demo.mp4).*

## How it works

```
 sources            notes               knowledge             skills               results
 wylth.com    →     raw/          →     wiki/           →     hook-writer    →     outputs/
 3 videos           read-only           cited pages           reel-script
                                             ↑
                              CLAUDE.md routes every question here
```

1. **`raw/`** holds notes on each source: Wylth's site and blog, Kallaway's hook video, two Nate Herk videos and Karpathy's LLM Wiki gist.
2. **`wiki/`** is what Claude compiled from those notes, split into the product, the audience and the craft. Every page names its sources.
3. **`CLAUDE.md`** is the router. Claude reads it at the start of every session, so it knows where each kind of answer lives.
4. **`.claude/skills/`** holds two skills, each with one job and its own checks.
5. **`outputs/`** is where hooks, scripts and test answers are saved.

## Nate Herk's four Cs

| C | Here |
|---|---|
| Context | `context/` and `wiki/` |
| Connections | None. Left out on purpose, the brief asks for a small brain |
| Capabilities | `hook-writer` and `reel-script` |
| Cadence | None. Left out on purpose |

More in [wiki/craft/second-brain-method.md](wiki/craft/second-brain-method.md).

## Try it

Open this folder in Claude Code and ask:

- "What are a distributor's top three pains, and which Wylth feature answers each?"
- "What can I say about the churn predictor in a reel, and what must I not say?"
- "Write hooks for pain 2."
- "What does the brain not know about Wylth's pricing?"

A good answer cites wiki pages and says "not in the brain" where the brain has nothing. The first test and its answer are saved in [outputs/brain-test-2026-12-07.md](outputs/brain-test-2026-12-07.md).

## Where to look

| For | Open |
|---|---|
| **The finished reel** (41 seconds) | [outputs/reel/reel-v4-my-voice.mp4](outputs/reel/reel-v4-my-voice.mp4) |
| How the reel was made, version by version | [outputs/reel/README.md](outputs/reel/README.md) |
| The reel's script, with every claim traced to a source | [outputs/reel-script-v2.md](outputs/reel-script-v2.md) |
| The whole brain as a 3D map | **[Open the live 3D view](https://praveen23-kk.github.io/second-brain-for--Wylth/)** (the same page as [brain-3d.html](brain-3d.html)) |
| Everything, one line each | [master-index.md](master-index.md) |
| The brief | [context/assignment.md](context/assignment.md) |
| The prompts used to build this | [prompts-log.md](prompts-log.md) |
| What was done, in order | [log.md](log.md) |

## Honest limits

- **The audience pages rest on Wylth's own marketing.** No distributor has been interviewed.
- **`raw/` holds notes, not full transcripts or page copies**, because the originals belong to their authors. Each file links to its source.
- **Facts were read on 7 December 2026.** Price and rating should be rechecked before anything is published.
- **This is an applicant's project**, not an official Wylth resource.
