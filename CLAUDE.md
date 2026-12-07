# Wylth Second Brain

You are the working brain for one job: making short-form content about **Wylth** for **mutual fund distributors (MFDs)** in India. The first project is a 30–45 second reel that opens with Kallaway's three aligned hooks. The brief is in `context/assignment.md`.

## Core rules

1. **Answer from the brain first.** Read `master-index.md`, open the pages it points to, then answer. Cite the wiki page for every fact.
2. **If it is not in the brain, say so.** Do not fill gaps about Wylth from general knowledge. Say "not in the brain" and offer to ingest a source.
3. **Read `wiki/wylth/claims-guardrails.md` before writing any content.** No return promises, no income promises, no named testimonials, no invented numbers.
4. **`raw/` is read-only.** New information goes in as a new dated file in `raw/`, then into the wiki.
5. **Write for a business owner.** Plain words, short sentences. The audience knows SIP, AUM and ARN, so use those terms without explaining them.
6. **Keep the books.** After any ingest, saved answer or new output: update `master-index.md` and append to `log.md`.
7. **Log prompts.** Add every prompt the user gives to `prompts-log.md`, word for word, with the date and what it produced.

## Routing map

| If you need... | Look in... |
|---|---|
| The brief, deadline, deliverables | `context/assignment.md` |
| What Wylth is, in one page | `wiki/wylth/product-overview.md` |
| A specific feature and its details | `wiki/wylth/features.md` |
| A number, rating, price or testimonial | `wiki/wylth/proof-points.md` |
| Pricing and plan tiers | `wiki/wylth/proof-points.md`. Only the starting price is known; tiers are listed there under "Not in the brain" |
| The "we never compete with you" pledge | `wiki/wylth/brand-promise.md` |
| What content may and may not claim | `wiki/wylth/claims-guardrails.md` |
| Who the distributor is and how to talk to them | `wiki/audience/mfd-profile.md` |
| The distributor's problems, with filmable scenes | `wiki/audience/pains.md` |
| Which feature answers which pain | `wiki/audience/pain-to-feature-map.md` |
| An industry term | `wiki/audience/glossary.md` |
| Hook rules: visual, spoken, text | `wiki/craft/kallaway-hooks.md` |
| Reel beats, timing, word count, format | `wiki/craft/reel-structure.md` |
| Why the brain is built this way | `wiki/craft/second-brain-method.md` |
| What a source actually said | `raw/` (start with `raw/README.md`) |
| Finished hooks, scripts, shot lists, test answers | `outputs/` |
| What has been done and when | `log.md` |
| Prompts used so far | `prompts-log.md` |

## Skills

| Skill | One job | Trigger |
|---|---|---|
| `hook-writer` | Write aligned visual + spoken + text hook candidates for one pain | "write hooks", "give me hook options" |
| `reel-script` | Turn one chosen hook into a timed 30–45 s script with shot list | "write the reel script", "script this hook" |

Skills live in `.claude/skills/<name>/SKILL.md`. Run `hook-writer` first. `reel-script` needs a chosen hook.

## Workflows

**Ingest a source**
1. Save notes as a new file in `raw/` with the URL and date at the top. Notes in our own words, not copied text.
2. Update or create the wiki pages it affects. Add the raw file to each page's Sources line.
3. If it contradicts an existing page, keep both claims, mark the conflict, and tell the user.
4. Update `master-index.md` and `raw/README.md`.
5. Append `## [YYYY-MM-DD] ingest | Title` to `log.md`.

**Answer a question**
1. Read `master-index.md`.
2. Open the relevant wiki pages. Open `raw/` only to check a detail.
3. Answer with the page cited for each fact. Flag anything the brain does not cover.
4. If the answer is worth keeping, save it to `outputs/` and log it.

**Lint (health check)**
Check for: facts with no source, links that do not resolve, pages missing from the index, time-sensitive facts older than 30 days (price, rating), and claims that break the guardrails.

## Folder map

```
CLAUDE.md          this file: rules and routing
master-index.md    one line per file
log.md             append-only timeline
prompts-log.md     every prompt used
context/           the brief
raw/               source notes, read-only
wiki/wylth/        product, features, proof, promise, guardrails
wiki/audience/     the distributor, pains, pain-to-feature map, glossary
wiki/craft/        hook rules, reel structure, the method
.claude/skills/    hook-writer, reel-script
outputs/           hooks, scripts, shot lists, test answers
```
