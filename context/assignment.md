# The assignment

**What this is:** the brief this brain was built to answer. It is context that does not change, so it lives here and not in the wiki.

- **Role applied for:** AI Implementation Intern at Wylth
- **Received:** 7 December 2026 (by email; the email itself is not stored in this repo, this is a paraphrase)
- **Deadline:** Wednesday, 9 December 2026

## What was asked

1. Build a small second brain in Claude, the way Nate Herk sets one up.
2. Use it to make a **30 to 45 second reel** on how Wylth can change a mutual fund distributor's life.
3. Open the reel with **Kallaway's three hooks**: a visual hook, a spoken hook and a text hook.
4. Send the reel and a link to the second brain, and keep the prompts used.

## References given

- Kallaway on hooks: https://www.youtube.com/watch?v=onQoYdxWXdA
- Nate Herk's channel: https://www.youtube.com/@nateherk
- Nate Herk examples: https://www.youtube.com/watch?v=yysILVsfLFM and https://www.youtube.com/watch?v=9KOtMsZ9I28

## How each requirement is met in this repo

| Requirement | Where |
|---|---|
| Second brain, Nate Herk's way | Whole repo. Method notes in [wiki/craft/second-brain-method.md](../wiki/craft/second-brain-method.md) |
| Reel, 30–45 s, about Wylth for MFDs | `outputs/` (script and shot list), produced by the `reel-script` skill |
| Three aligned hooks | `outputs/`, produced by the `hook-writer` skill from [wiki/craft/kallaway-hooks.md](../wiki/craft/kallaway-hooks.md) |
| Prompts used | [prompts-log.md](../prompts-log.md) |

## Things worth noticing about the brief

- Both Nate Herk example videos are recorded in Codex. He says in the first one that `AGENTS.md` and `CLAUDE.md` are the same file under different names, so the method transfers to Claude unchanged.
- The reel's audience is the **distributor**, not the end investor. It sells software to a business owner.
- "Small" is part of the brief. This brain covers Context and Capabilities and stops there on purpose.
