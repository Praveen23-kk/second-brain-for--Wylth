# Prompts log

Every prompt used to build and run this brain, word for word, in order. Typos are left in on purpose: these are the real prompts.

Tool: Claude Code (desktop app), model Claude Fable 5.2.

---

## Prompt 1 — build the brain

**Date:** 2026-12-07
**Attached:** the assignment email (not stored in this repo; paraphrased in [context/assignment.md](context/assignment.md))
**Pasted with it:** a plan for the assignment, reproduced below

**Typed instruction:**

> start the Build first build the brain then the videos ok before makeing the reel let me know once ok

**Pasted plan:**

> The task in one line: build a small, organised knowledge folder that Claude works from (the "second brain"), use it to script and make a 30–45 second reel about Wylth for mutual fund distributors, and send both by Wednesday, 9 December, along with the prompts you used.
>
> One thing to know first: both "Nate Herk examples" in the email turn out to be Codex videos, one a GPT-6 Astra second-brain build and the other on Codex skills. The method carries over to Claude unchanged; his `AGENTS.md` becomes `CLAUDE.md`.
>
> **Part 1: The second brain (about 2–3 hours)**
>
> Nate's method stacks four layers, built in order: Context (files Claude reads), Connections (live tools), Capabilities (skills for repeat tasks) and Cadence (scheduled runs). A `CLAUDE.md` file at the root does the routing, so Claude learns from it where each thing lives. His own advice favours the lowest level that fixes your actual problem, so for a "small" brain, Context plus Capabilities is enough.
>
> Build it as a folder in Claude Code:
>
> ```
> wylth-second-brain/
> ├── CLAUDE.md          ← router: what this brain is for, where to look
> ├── master-index.md    ← one-line summary of every file
> ├── wiki/
> │   ├── wylth/         ← product, features, pricing, proof points
> │   ├── audience/      ← the distributor's day, pains, objections
> │   └── craft/         ← Kallaway's hook rules, reel structure
> ├── raw/               ← pasted website copy, video transcripts
> ├── .claude/skills/
> │   ├── hook-writer/   ← produces aligned visual + spoken + text hooks
> │   └── reel-script/   ← turns a hook into a timed 30–45s script
> ├── outputs/           ← hooks, script, shot list
> └── prompts-log.md     ← every prompt you used (they asked for this)
> ```
>
> 1. Fill `raw/` with Wylth's website copy and transcripts of the three reference videos.
> 2. Ask Claude to turn raw into wiki pages and update the index.
> 3. Write the two skills, each with one job.
> 4. Test it: ask a question only the brain could answer, such as "what are a distributor's top three pains and which Wylth feature answers each?"
>
> Put it on a public GitHub repo; that is your "link to your second brain".
>
> **Part 2: The reel**
>
> Kallaway's rule is that what's on screen, what you say and the overlay text all land the same idea, built around one subject and one question in the viewer's mind. You get roughly the first two seconds for the visual to stand out.
>
> Strong material from Wylth's own site:
>
> - Pains: distributors hold under 10% of client wallet share, lose time stitching reports together, and hop between tools.
> - Features: a Client Churn Predictor scores which clients look likely to redeem, plus paperless transactions through BSE Star MF, NSE MF and MFU.
>
> An example of an aligned hook to start from:
>
> - Visual: a phone showing a client flagged red on a dashboard.
> - Spoken: "This client is about to redeem, and his distributor has no idea."
> - Text: "He's about to lose this client."
>
> Then the beats: hook (0–5s), the distributor's messy day (5–15s), Wylth fixing it with two or three features (15–35s), and a call to action (35–45s). That is about 90–110 spoken words. Stick to claims from Wylth's site and avoid promising returns.
>
> **Part 3: Submit**
>
> Reply to [the recruiter] with the reel file, the repo link and `prompts-log.md`

*Two edits were made to the pasted plan for this public log: broken source-link fragments were removed, and the recruiter's name was replaced with a placeholder. Nothing else was changed.*

**What Claude did with it**

1. Read wylth.com (home, platform, offerings, about, FAQ) and three Wylth blog posts in a browser.
2. Read the three reference videos: the two Nate Herk videos from their YouTube transcripts, Kallaway's from a third-party transcript page. Also read the Karpathy LLM Wiki gist that Nate Herk links.
3. Checked the pasted plan against the sources before using it. Confirmed: both Nate Herk videos are Codex videos and he says AGENTS.md equals CLAUDE.md; the four Cs; the "less than 10% wallet share" line on Wylth's site. Not confirmed, so not used: the "favours the lowest level" advice, which is not in either example video.
4. Wrote source notes to `raw/`, compiled twelve wiki pages, wrote `CLAUDE.md`, `master-index.md`, two skills, `README.md` and `log.md`.
5. Changes from the pasted plan: `raw/` holds notes in our own words, not pasted copy or full transcripts, because the repo is public and the originals belong to their authors. Added `context/assignment.md`, `log.md`, a claims-guardrails page and a glossary.
6. Stopped before the reel, as instructed.

**Produced:** everything in this repo except later `outputs/`.

---

## Prompt 2 — test the brain

**Date:** 2026-12-07
**Given to:** a fresh Claude agent with no memory of the build, read-only, no web access

> You are testing a knowledge folder ("second brain") at `H:\AI Second Brain`. Do NOT edit, create or delete any files. Read only. Do not use the web. Use only what is in that folder; do not add anything from your own general knowledge.
>
> Start by reading `H:\AI Second Brain\CLAUDE.md` and follow its rules and routing map to find what you need.
>
> Then answer these three questions exactly as a user of the brain would get them answered:
>
> Q1. What are a mutual fund distributor's top three pains, and which Wylth feature answers each? Give the single most quotable detail for each feature.
>
> Q2. I want to say in a reel: "Wylth guarantees you'll never lose a client again, and distributors on Wylth have grown 10X." Can I? If not, what can I say instead?
>
> Q3. What are Wylth's plan tiers and what does each tier include?
>
> For every fact in your answers, cite the file path it came from. If the brain does not contain something, say "not in the brain" rather than guessing.
>
> After the answers, add a short section "Test notes" with:
> - The list of files you opened, in the order you opened them.
> - Any broken links, anchors that don't exist, contradictions between pages, facts stated in a wiki page that you could not find in the raw/ file it cites, or anything confusing about the routing. Be specific (file and line/heading). Check at least the links and anchors in `wiki/wylth/features.md` and `master-index.md`.
> - Whether CLAUDE.md's routing map sent you to the right place on the first try for each question.

**Result:** all three answered correctly. The tester also found ten defects, including that an earlier version of this entry was a shortened copy of the prompt. All ten are listed, with the fix for each, in the output file.

**Why these three questions:** Q1 tests retrieval across two folders. Q2 tests the guardrails, using a sentence that breaks three of them. Q3 asks for something the brain does not have, to see whether it admits that.

**Produced:** [outputs/brain-test-2026-12-07.md](outputs/brain-test-2026-12-07.md)

---

## Prompt 3 — write the hooks

**Date:** 2026-12-07

> Yes, write hooks

**Context:** this answered Claude's question "Shall I start the reel by writing the hook options?" after the brain was built and tested.

**What Claude did with it:** ran the `hook-writer` skill as written in `.claude/skills/hook-writer/SKILL.md`. No pain was named, so the skill's default applied: two candidates on pain 1 and two on other pains. Each candidate went through the skill's objective checks, Kallaway's four-question audit and the alignment test before being shown.

**Produced:** [outputs/hooks-2026-12-07.md](outputs/hooks-2026-12-07.md)

---

## Prompt 4 — choose the hook and write the script

**Date:** 2026-12-07

> Candidate 1

**Context:** this answered Claude's question "Which hook should I turn into the script?"

Claude then asked two multiple-choice questions before writing, because the `reel-script` skill says not to guess them. The answers chosen:

- How will the reel be made? → **Screen and text (Recommended)**
- What language should the spoken lines and on-screen text be in? → **English**

**What Claude did with it:** ran the `reel-script` skill on candidate 1.

**Produced:** [outputs/reel-script-v1.md](outputs/reel-script-v1.md)

---

## Prompt 5 — independent check of the script

**Date:** 2026-12-07
**Given to:** a fresh Claude agent with no memory of the script being written, read-only, no web access. This is the skill's "second reader" step.

> You are an independent checker. Read only; do NOT edit, create or delete any files. Do not use the web. Do not use your own knowledge of the company; use only the files named below.
>
> Files:
> - The script to check: `H:\AI Second Brain\outputs\reel-script-v1.md`
> - The rules it must obey: `H:\AI Second Brain\wiki\wylth\claims-guardrails.md`
> - The knowledge base that claims must come from: every file under `H:\AI Second Brain\wiki\` (and, only to settle a doubt, `H:\AI Second Brain\raw\`)
>
> Ignore the script's own "Verification" and "Claims table" sections as evidence: they were written by the script's author. Check the script table itself (the Visual, Spoken and On-screen text columns, and the end card) from scratch.
>
> Do these checks and report results:
>
> 1. Count the spoken words yourself, shot by shot (contractions and possessives count as one word, "SIPs" is one word). Give the per-shot counts and the total. Say whether your total matches the script's stated 95.
> 2. Check arithmetic on timings: are the time ranges contiguous, does any shot exceed 4 seconds, what is the total length, and what speaking rate (words per second) does each voiced shot imply? Flag any shot whose implied rate is above 3.2 or below 2.0 words per second.
> 3. For EVERY factual statement that appears in the Spoken column, the On-screen text column, or on a mock screen described in the Visual column, find the exact supporting line in the wiki and quote the file path and heading. List any statement you cannot find support for, and any statement that says more than the wiki line supports (for example, stronger certainty, wider scope, or an invented number presented as real).
> 4. Go through all eleven rules and the pre-ship checklist in claims-guardrails.md one at a time and say pass or fail for each, with the shot number for any fail or borderline case. Pay particular attention to: whether the mock screens could be mistaken for real Wylth UI or real client data; whether "Risk 82", "2 SIPs missed", "₹18,40,000" and similar invented figures are adequately labelled; whether shot 12 ("Stop finding out too late") implies a guarantee or prevention; and whether the wording of Wylth's promise in shots 10–11 matches what the wiki says.
> 5. Check the hook against `H:\AI Second Brain\wiki\craft\kallaway-hooks.md`: do the visual, spoken and text hooks in shots 1–2 point at one subject and plant one question? Does shot 3 continue the same subject?
> 6. Read the Spoken column aloud in your head as one piece. Note any line that is awkward to say, ambiguous on first hearing, or where "them" / "it" has an unclear referent.
>
> Finish with a short prioritised list: "Must fix", "Should fix", "Fine as is". Be specific and brief. If something is fine, say so plainly rather than inventing a problem.

**Result:** it confirmed the word count, timings, hook alignment and the three feature claims, and found 14 problems the author's own checks had passed.

**Produced:** [outputs/reel-script-v2.md](outputs/reel-script-v2.md), which lists all 14 findings and the change made for each.

---

## Prompt 6 — re-check the revised script

**Date:** 2026-12-07
**Given to:** the same checking agent as Prompt 5, as a follow-up

> Re-check request: a revised script now exists at `H:\AI Second Brain\outputs\reel-script-v2.md`. Same rules as before: read only, no web, no edits, ignore the script's own Verification / Claims / "Changes from v1" sections as evidence.
>
> The wiki changed in these places since you last read it, so re-read them: `wiki\wylth\product-overview.md` (new "How a distributor starts" row), `wiki\wylth\features.md` (churn predictor Detail), `wiki\craft\kallaway-hooks.md` (house limits at the bottom), `wiki\craft\reel-structure.md` (beat table rows 1–2 and body rules 7–9). There is one new raw file: `raw\wylth-site-cta-2026-12-07.md`.
>
> Please report, briefly:
> 1. Your own per-shot spoken word count and total for v2, and whether it matches the stated 97.
> 2. Timings: contiguous? any shot over 4 s? total? any voiced shot outside 2.0–3.2 words per second?
> 3. For each of your earlier "Must fix" and "Should fix" items, one line: fixed, partly fixed, or not fixed, with the shot number.
> 4. Anything NEW that v2 introduced which is unsupported by the wiki, breaks a guardrail, contradicts another shot, or is awkward to say. Look hardest at shots 4, 6, 7, 8, 10–11, 13 and the running caption rule at the top of the file.
> 5. Does the "Exact text on it" column of the shot list agree with the Visual column of the script table for every asset? List any mismatch.
> 6. A final line: "ready to produce" or "not ready", with the reason.
>
> If something is fine, say so plainly. Do not invent problems.

**Result:** "Ready to produce." Six small points raised and applied to v2 without changing a spoken line.

---

## Prompt 7 — build the reel

**Date:** 2026-12-07

> Yes, build it

**Context:** this answered Claude's question "Shall I start building the animated reel from this script?"

**What Claude did with it**

1. Checked what the machine already had: Python, Pillow, and an ffmpeg binary inside the imageio-ffmpeg package. Nothing was installed.
2. Wrote `outputs/reel/render_reel.py`, which draws each of the 14 shots frame by frame.
3. Previewed 20 frames as contact sheets before rendering, then rendered 1,260 frames to a silent MP4.
4. Made a scratch voiceover with the offline Windows voice, fitted each line to its shot, added a chime, and joined it to the picture.
5. Pulled 15 frames back out of the finished file to check it. Found one overlap in shot 5, fixed it and rendered again.

**Produced:** `outputs/reel/reel-v1-silent.mp4`, `outputs/reel/reel-v1-scratch-voice.mp4`, and the three build scripts. See [outputs/reel/README.md](outputs/reel/README.md).

---

## Prompt 8 — who records the voice

**Date:** 2026-12-07

> I'll record it

**Context:** this answered Claude's question "Will you record the voiceover yourself?"

**What Claude did with it:** wrote `outputs/reel/add_voice.py`, which joins one phone recording to the silent reel, and added a recording guide to [outputs/reel/README.md](outputs/reel/README.md). The first version of the tool produced a file with almost no sound; testing caught it and it was rewritten.

**Produced:** `outputs/reel/add_voice.py`

---

## Prompt 9 — hold GitHub

**Date:** 2026-12-07

> Not yet

**Context:** this answered Claude's question "While you record, shall I prepare the folder for GitHub?" Nothing was done.

---

## Prompt 10 — name, purpose and voice

**Date:** 2026-12-07 (spoken, transcribed)

> My name is K. Praveen Kumar, and I have made this reel to like get awareness about this company and know to the world how they work and operate. And that's all it. Uh, it's just a sample voice of me, so that my voice should be there in this.

**What Claude did with it:** put the name on the end card and re-rendered both reel files. Looked for a voice recording in the project folder and found none, so asked for the audio file. The words above arrived as text only.

**Produced:** updated `outputs/reel/reel-v1-silent.mp4` and `outputs/reel/reel-v1-scratch-voice.mp4`

---

## Prompt 11 — make it more dynamic

**Date:** 2026-12-07

> https://github.com/artemnovitckii/claude-animation-skills  use this and Make the Reel more Interactive and amzaing for this

**What Claude did with it**

1. Read the repo's README and three of its skill files.
2. Did not install or run the repo. Its installer downloads a headless browser, Node packages and about 1 GB of models and is built for macOS and Linux. Claude said so and left that choice to the user.
3. Applied the repo's written style notes by hand in the existing renderer: camera motion, whip transitions, impact shakes and flashes, word-by-word captions, glow, and sound effects with a ducked music bed made in code.
4. Read "interactive" as "more dynamic", since a video cannot be interactive, and said so.
5. Previewed 30 frames with the Instagram safe area drawn on, fixed three faults, rendered, measured the sound, rebalanced it, and checked 20 frames from the finished file.

**Produced:** `outputs/reel/reel-v2-silent.mp4`, `outputs/reel/reel-v2-scratch-voice.mp4`, `outputs/reel/sound_design.py`

---

## Prompt 12 — keep the music

**Date:** 2026-12-07

> Keep the music

**Context:** this answered Claude's question "Having watched it with sound, do you want to keep the music?" Music was already the default, so nothing changed.

---

## Prompt 13 — a v3 in another style, with a Fish voice

**Date:** 2026-12-07

> https://github.com/haiderfarooq3/paper-reel  use this repo and make a v3 video and Use the Voice of https://github.com/fishaudio/fish-speech  for the video

**What Claude did with it**

1. Read both repos and checked this machine's hardware.
2. paper-reel only runs on macOS, so it was not installed. Claude rebuilt its cut-paper look from its written style notes in a new renderer, without its mascot, code or art.
3. fish-speech needs at least 24 GB of graphics memory and this laptop has 4 GB, so it was not installed and nothing was downloaded. Claude wrote a paste-ready script file and explained how to get a Fish voice from their website.
4. Previewed 34 frames, fixed five layout faults, rendered, added a new set of sound cues, measured the sound, and checked 21 frames from the finished file.

**Produced:** `outputs/reel/render_paper.py`, `outputs/reel/reel-v3-silent.mp4`, `outputs/reel/reel-v3-scratch-voice.mp4`, `outputs/reel/voiceover-script.txt`

---

## Prompt 14 — record my own

**Date:** 2026-12-07

> Record my own

**Context:** this answered Claude's question about how to get the real voice onto the reel. Claude gave the recording steps.

---

## Prompt 15 — a spoken read that arrived as text

**Date:** 2026-12-07 (spoken, transcribed by the app)

> This is how you find out your last client. A redemption quest, no warning, but the sign where for weeks missing SIPs, a big withdrawal, nobody joins the dot. Winlet joins them for you. Its chunk predictor rate client risk 0 to 100. Update weekly with a reason, so you call first. Then place several clients order from one card to paperless. Your clients see your brand on your app. Promise never to run its own mutual fund distribution business. The clients are yours. Next time you see coming, ask for a demo.

**What Claude did with it:** checked the folder, found no audio file, and explained that only the transcribed text had arrived. Listed the lines where the transcript differed from the script.

---

## Prompt 16 — clone my voice and make v4

**Date:** 2026-12-07
**Attached:** a 14.6-second voice recording (kept out of the published project)

> use this video and clone it for my script and give me a update v4 video with my voice over

**What Claude did with it**

1. Measured the recording: 14.6 seconds, very quiet, so a voice sample and not a read of the script.
2. Found no cloning software on the laptop and asked how to proceed, with three options. Answer chosen: **Install and clone here (Recommended)**.
3. Installed Chatterbox in its own folder, cleaned the sample into a reference clip, generated the twelve lines, and re-timed the cut-paper reel to them.

The user then asked several times whether v4 was ready ("give me the v4 video once it's done", "is the v4 video ready now"). Each time Claude checked and reported where the install or the clone had got to.

**Produced:** `outputs/reel/reel-v4-my-voice.mp4`, `outputs/reel/clone_voice.py`, `outputs/reel/make_timing.py`, `outputs/reel/timing-v4.json`

---

## Prompt 17 — the voice is approved

**Date:** 2026-12-07

> Yes, it's good

**Context:** this answered Claude's question "After listening, does the cloned voice sound right to you?" v4 became the version to submit.

---

## Prompt 18 — hold GitHub again

**Date:** 2026-12-07

> Not yet

**Context:** this answered "Shall I prepare the second brain for GitHub now?" Nothing was done.

---

## Prompt 19 — a 3D view of the brain

**Date:** 2026-12-07

> can i see the 3d View of mt second brain

**What Claude did with it:** wrote `build_brain_3d.py`, which maps every file and the links between them, and generated `brain-3d.html`, a self-contained 3D map that turns, zooms and opens each file's summary on a click. Opened it in a browser and checked it works.

**Produced:** [brain-3d.html](brain-3d.html), `build_brain_3d.py`

---

## Prompt 20 — a .gitignore

**Date:** 2026-12-07

> make a gitignore also

**What Claude did with it:** replaced the short `.gitignore` made earlier with a full one, and tested it on a throwaway copy to list exactly what would be left out and what would be published.

**Produced:** `.gitignore`

---

## Prompt 21 — publish

**Date:** 2026-12-07

> push it to github now https://github.com/Praveen23-kk/second-brain-for--Wylth.git  this is the repo

**What Claude did with it:** confirmed the repository was public and empty, scanned the files for anything private, committed 56 files with the account's no-reply address, pushed, and then checked on GitHub that the commit and the file list matched.

**Produced:** https://github.com/Praveen23-kk/second-brain-for--Wylth

---

## Prompt 22 — draft the reply, and the final video

**Date:** 2026-12-07

> yes draft in this chat only and give me the last video

**What Claude did with it:** sent the final reel file and wrote a draft reply to the recruiter in the chat. Nothing was sent and the draft was not saved to a file.

---

## Prompt 23 — GitHub Pages for the 3D view

**Date:** 2026-12-07

> turn on github pages for the 3d view

**What Claude did with it:** pushed a `gh-pages` branch containing only the 3D map. GitHub turned Pages on for it automatically. Checked the live page in a browser, then linked it from the README.

**Produced:** https://praveen23-kk.github.io/second-brain-for--Wylth/

---

## Prompt 24 — the recording in the README

**Date:** 2026-12-07
**Attached:** a 47-second screen recording of the 3D view (the original is not in the project)

> can you added this in readme in github if possiable

**What Claude did with it:** checked the recording frame by frame before publishing, cropped out the browser tabs and bookmarks that were visible in it, and made a short animation that plays in the README plus a compressed full-length video linked beneath it. GitHub cannot play a repository video inside a README, which is why the animation is a GIF.

**Produced:** `assets/brain-3d-demo.gif`, `assets/brain-3d-demo.mp4`

---

## Prompts for the next steps (not run yet)

**Voiceover**
> My recording is in outputs/reel, called [file name]. Join it to the reel.
