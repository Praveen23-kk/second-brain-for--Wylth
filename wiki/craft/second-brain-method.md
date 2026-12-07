# Craft — how this second brain follows Nate Herk's method

**Sources:** [raw/nate-herk-second-brain.md](../../raw/nate-herk-second-brain.md), [raw/nate-herk-skills.md](../../raw/nate-herk-skills.md), [raw/karpathy-llm-wiki.md](../../raw/karpathy-llm-wiki.md) · **Last checked:** 2026-12-07

## The four Cs, and what this brain does with each

| C | Nate Herk's meaning | In this brain | Status |
|---|---|---|---|
| **Context** | Files about the business that rarely change | `context/` for the brief, `wiki/` for Wylth, the audience and the craft, all traced to `raw/` | Built |
| **Connections** | Live access to tools whose data changes daily | None wired in. A browser was used once to read the sources. There is no daily-changing data in this project | Left out on purpose |
| **Capabilities** | Skills for repeatable jobs | Two skills: `hook-writer` and `reel-script` | Built |
| **Cadence** | Scheduled agents and automations | None | Left out on purpose |

He is clear that the order matters and that skills built without context come out generic. The brief asks for a *small* brain, so this one stops after Capabilities.

**If it grew:** the first Connection would be a scheduled re-read of wylth.com, because price and rating are the facts most likely to go stale. The first Cadence would be a weekly lint.

## The router file

His point: the agent reads the router before every message, so it should be short rules plus a routing map of "if you need X, look in Y". [CLAUDE.md](../../CLAUDE.md) follows that shape. His videos use `AGENTS.md` because they are recorded in Codex. He says the two files are the same thing.

## The wiki layer (Karpathy's pattern, which Nate Herk uses)

| Layer | Here | Rule |
|---|---|---|
| Raw sources | `raw/` | Read-only |
| Wiki | `wiki/` | Written and maintained by Claude, every page cites raw |
| Schema | `CLAUDE.md` | Edited by the human and Claude together |
| Index | `master-index.md` | One line per file, read first on any question |
| Log | `log.md` | Append-only, one dated entry per ingest, query or lint |

Operations: **ingest** (new source → notes in raw → wiki pages updated → index and log updated), **query** (read index → open pages → answer with citations), **lint** (check for stale facts, broken links, uncited claims).

## The six skill rules, and how the two skills apply them

| Rule | `hook-writer` | `reel-script` |
|---|---|---|
| 1. Reverse engineer the output | The output format is fixed first: candidates in a table with visual, spoken, text, subject, question | The output format is fixed first: a timed three-track table, word count, claims table, shot list |
| 2. One job, one trigger | Only writes hooks. Triggered by "write hooks" | Only turns a chosen hook into a script. Triggered by "write the reel script" |
| 3. Freedom level | High freedom on wording, strict on the checks | Strict on timing, word count and claims. Free on phrasing |
| 4. Verification loop | Objective limits plus Kallaway's four-question audit, run before showing anything | Word count, timing, claims traced to the wiki, guardrails |
| 5. Walk down the models | Not done yet | Not done yet |
| 6. Bike method | Each skill ends with a feedback log that is updated after every run | Same |

## His three tests, applied here

1. **Would the brain answer a teammate's question better than you could from memory, with sources?** Tested: see `outputs/brain-test-2026-12-07.md`.
2. **Less context switching.** The reel can be scripted without reopening the Wylth site or the videos.
3. **Knowledge leaves your head.** Guardrails, numbers and hook rules are written down, so they do not rely on memory.

## What was not copied

- His free starter kit of skills (onboard, audit, link, level up, 3D brain) was not installed. The structure here was built by hand to fit one project.
- The 3D brain visualisation.
- The "grill me" interview skill. It would be the right next step, because the audience pages rest on Wylth's marketing and not on a real distributor's words.
