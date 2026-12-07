# Andrej Karpathy — "LLM Wiki" gist

- **URL:** https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- **Read on:** 2026-12-07
- **Why it is here:** Nate Herk links this gist and uses it for the wiki layer of his second brain. The `raw/` → `wiki/` → index → log pattern in this repo comes from it.

## Core idea

Instead of searching raw documents on every question, the model builds and maintains a persistent wiki of linked markdown pages that sits between you and the sources. Knowledge is compiled once and kept current, so it compounds. The human curates sources and asks questions. The model does the summarising, cross-referencing and filing.

## Three layers

| Layer | Holds | Who edits |
|---|---|---|
| Raw sources | The source documents | Nobody. Immutable. The model only reads them |
| The wiki | Model-written pages: summaries, entities, concepts, comparisons | The model owns it. The human reads it |
| The schema | A config file (`CLAUDE.md` or `AGENTS.md`) describing structure, conventions and workflows | Human and model together |

## Three operations

- **Ingest:** add a source to raw, ask the model to process it. It writes a summary, updates related pages, updates the index and appends to the log. He prefers one source at a time, supervised.
- **Query:** the model reads the index, opens the relevant pages and answers with citations. Good answers can be filed back as new pages.
- **Lint:** a periodic health check for contradictions, stale claims, orphan pages, concepts without a page, missing links and gaps.

## Two special files

- **index.md:** a catalogue of every page with a link and a one-line summary, grouped by category. Updated on every ingest. The model reads it first on a query.
- **log.md:** append-only timeline of ingests, queries and lint passes. Suggested entry heading format: `## [YYYY-MM-DD] ingest | Title`, so the latest entries can be pulled with a simple search.

## Notes

- No page template is required. The structure should be worked out per domain.
- Keeping the wiki in a git repo gives version history for free.
