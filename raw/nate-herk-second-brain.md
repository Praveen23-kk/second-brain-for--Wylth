# Nate Herk — "I Turned GPT-6 Astra Into the Ultimate AI Second Brain"

- **URL:** https://www.youtube.com/watch?v=yysILVsfLFM
- **Channel:** Nate Herk | AI Automation
- **Published:** 6 September 2026 · **Length:** 19:49
- **Read on:** 2026-12-07, from the video's own auto-generated transcript on YouTube
- **Note:** the video is recorded in Codex, not Claude. He says the method is the same in Claude Code and that `AGENTS.md` and `CLAUDE.md` hold the same content. This brain uses the Claude names.

## The core idea

An "AI operating system" is a folder of files and folders that the model reads, so it answers like someone who knows your business instead of a generic chatbot. He stresses that this is all you are building: files and folders that you own, which any agent or future model can read.

## The four Cs (his framework, in build order)

| C | What it is | His description |
|---|---|---|
| **Context** | Files about you and the business | Things that rarely change: what the business does, goals, the customer avatar, pain points |
| **Connections** | Live access to everyday tools | Data that changes daily: email, chat, tasks, finance. The model reaches for it when needed |
| **Capabilities** | Skills | Repeatable processes the agent can run |
| **Cadence** | Automations and scheduled agents | Things that run on their own |

- He groups the first two as the **second brain** and the last two as the **AI OS**.
- Order matters. Skills and automations built without context and connections come out generic.

## Three tests that the brain is working

1. A teammate asks a question and you realise the brain would answer it better and faster, with exact sources.
2. Context switching drops: you can do the work from one interface instead of many tabs.
3. Knowledge leaves your head: you trust retrieval instead of trying to remember.

## The router file (AGENTS.md / CLAUDE.md)

- The model reads this file before every message, which is why it matters.
- His own file is short: who the assistant is and its job, a few core operating rules (be concise, formatting preferences), then a **routing map** that makes up most of the file.
- The routing map is a list of "if you need X, look in Y" rules so the agent knows where everything lives.
- A folder layout that is intuitive to a human is also easier for the agent to crawl.

## Build steps for a beginner

1. Create an empty folder and open it as a project.
2. Run an onboarding step that interviews you (seven questions in his kit) and creates the structure.
3. It creates a `context/` folder with markdown files (in his demo: about the business, about me, priorities), the router file, and a voice reference built from samples of your writing.
4. Test with a fresh chat: "who am I?" It should read the profile first.
5. List the tools you use (he thinks in terms of revenue, customers, calendar, comms, tasks, meetings, knowledge) and ask the agent how to connect each one.
6. Run an **audit**: scores the system across the four Cs and saves a dated report to an `audits/` folder so you can track improvement.
7. Run **level up**: reads the audit and suggests what to build next.
8. Keep looping: audit, level up, build.

## Getting knowledge out of your head

- A "grill me" skill interviews you relentlessly on one topic and saves each interview as a file. He recommends repeated 20–30 minute sessions on priorities, team, goals and so on.

## LLM wiki

- To turn a pile of files into linked knowledge he uses Andrej Karpathy's LLM Wiki method: the model crawls the sources and builds a wiki with relationships between pages. See [karpathy-llm-wiki.md](karpathy-llm-wiki.md).
- He keeps separate wikis per domain (videos, business knowledge, meetings).
- His "3D brain" is a visualisation of those links. It is optional and not part of this build.

## Model choice

- Use the most capable model to build and get familiar, then try cheaper models and lower effort settings for everyday knowledge work, because the top model uses up limits faster.

## What his free kit contains (for reference)

Five skills: onboard, audit, link, level up, 3D brain. Plus "grill me". This brain did not install the kit; it applies the method by hand at a smaller size.
