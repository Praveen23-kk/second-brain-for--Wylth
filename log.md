# Log

Append-only. Newest at the bottom. Entry format: `## [YYYY-MM-DD] type | title`, where type is ingest, build, query, output or lint.

## [2026-12-07] ingest | Wylth website (home, platform, offerings, about, FAQ)
- Notes: `raw/wylth-site-2026-12-07.md`
- Wiki pages created: `wiki/wylth/product-overview.md`, `features.md`, `proof-points.md`, `brand-promise.md`
- Flag: the hero "Total AUM / Live SIPs" widget showed different numbers on two loads. Recorded as not quotable.

## [2026-12-07] ingest | Wylth blog (three posts)
- Notes: `raw/wylth-blog-2026-12-07.md`
- Wiki pages created: `wiki/audience/mfd-profile.md`, `pains.md`, `pain-to-feature-map.md`, `glossary.md`
- Flag: the audience pages rest on Wylth's own description of its customer. No distributor interviewed.

## [2026-12-07] ingest | Kallaway, "How to Create a Killer Hook (Impossible to Skip)"
- Notes: `raw/kallaway-killer-hook.md`
- Wiki pages created: `wiki/craft/kallaway-hooks.md`, `reel-structure.md`
- Flag: content notes came through a third-party transcript of auto-captions. He gives no body structure, so the reel beats are our own and labelled.

## [2026-12-07] ingest | Nate Herk, second brain video and skills video
- Notes: `raw/nate-herk-second-brain.md`, `raw/nate-herk-skills.md`
- Wiki page created: `wiki/craft/second-brain-method.md`
- Flag: both videos are recorded in Codex. He states that AGENTS.md and CLAUDE.md are the same file.

## [2026-12-07] ingest | Karpathy, LLM Wiki gist
- Notes: `raw/karpathy-llm-wiki.md`
- Used for: the raw → wiki → index → log pattern and this file's entry format.

## [2026-12-07] build | Router, index, guardrails, two skills
- Created: `CLAUDE.md`, `master-index.md`, `README.md`, `context/assignment.md`, `wiki/wylth/claims-guardrails.md`
- Skills created: `.claude/skills/hook-writer/SKILL.md`, `.claude/skills/reel-script/SKILL.md`
- Not built on purpose: Connections and Cadence.

## [2026-12-07] query | First brain test, three questions
- Asked by a fresh agent, read-only, no web: top three pains and features; a claim that breaks the guardrails; plan tiers (not in the brain).
- Result: all three answered correctly with sources. Saved to `outputs/brain-test-2026-12-07.md`.

## [2026-12-07] lint | Fixes from the brain test
- Added `raw/wylth-site-2026-12-07-addendum.md` for details that were read but not noted.
- Conflict recorded: Wylth's site says fifteen products while its category counters total sixteen. Only "15" is quotable.
- Pain 2 now maps to the same features on `features.md` and `pain-to-feature-map.md`.
- Added a pricing row to the routing map and a "Not in the brain" section to `proof-points.md`.
- Corrected Prompt 2 in `prompts-log.md` to the exact text.
- Still open: craft pages and non-Wylth raw notes have not been content-checked by a second reader. Skills have not been run.

## [2026-12-07] output | Hook candidates, first run of hook-writer
- Saved: `outputs/hooks-2026-12-07.md`. Four candidates: two on pain 1, one on pain 2, one on pain 7.
- Recommended: candidate 1, "The notification". Runner-up: candidate 2, "Flagged first".
- Caught by the skill's checks: candidate 2 said the distributor "already knows", which breaks guardrail 2. Reworded to "has already flagged the risk".
- Still open: no hook has been chosen by the user. No MFD-niche reels were studied, which Kallaway's fourth rule asks for.

## [2026-12-07] output | Reel script v1, first run of reel-script
- User chose candidate 1, screen-and-text style, English.
- Saved: `outputs/reel-script-v1.md`. 95 words, 13 shots, 40 s. Passed the author's own checks.

## [2026-12-07] lint | Independent check of script v1
- A fresh agent with only the script, the guardrails and the wiki confirmed word count, timings, hook alignment and the three feature claims.
- It found 14 problems the author's checks missed, mostly in the pictures: unlabelled mock screens, an invented "Call" button, an invented lock-screen alert, and a call to action with no source.

## [2026-12-07] ingest | Wylth site call to action
- Notes: `raw/wylth-site-cta-2026-12-07.md`. Wiki updated: `wiki/wylth/product-overview.md`.

## [2026-12-07] output | Reel script v2
- Saved: `outputs/reel-script-v2.md`. 97 words, 14 shots, 42 s. All 14 findings addressed.
- Rules changed as a result: spoken hook limit is now 15 words by 0:06 (was 25 words by 0:05, which cannot be spoken). Three body rules added to `wiki/craft/reel-structure.md`. Eight checks added to the `reel-script` skill and the second reader made mandatory.
- Missed guideline, accepted: the close is 25 words against a 12–20 guideline, because the promise is stated in full.

## [2026-12-07] lint | Second independent check, of script v2
- Same checker, re-run on v2. Count matched: 97 words, 42 s. Earlier findings fixed. Nothing unsupported, no guardrail broken. Verdict: ready to produce.
- Six small points applied to v2 in place, none changing a spoken line. Listed in the script under "Second independent check".
- Still open before production: the name on the end card, how "Wylth" is pronounced, and who records the voiceover.

## [2026-12-07] output | The reel, first build
- Built from `outputs/reel-script-v2.md` with Python and Pillow, encoded with the ffmpeg that ships in the imageio-ffmpeg package. Nothing installed.
- Saved in `outputs/reel/`: `reel-v1-silent.mp4` and `reel-v1-scratch-voice.mp4`. 42.00 s, 1080 × 1920, 30 fps, H.264.
- Checked by pulling frames from the finished file at 15 points. One fault found and fixed: in shot 5 the typed word "Wylth" overlapped a moving statement line. Re-rendered.
- The scratch voice is the offline Windows voice. It says "Wylth" as "wealth", which is a guess.
- Still open: a real voiceover, the name on the end card, the pronunciation, and no one outside the project has watched it.

## [2026-12-07] build | Voice-joining tool
- The user will record the voiceover. Added `outputs/reel/add_voice.py` so one phone recording can be joined to the silent reel with a single command.
- The first version of the tool wrote a file with only 0.3 s of sound and reported success. Caught by measuring the output, not by reading the exit code. Rewritten, and it now measures its own output and refuses to call a short sound track a success.
- Tested on four inputs: a phone-style m4a, a stereo 48 kHz mp3, a clip that is far too short, and a file that is not audio. All behaved as intended.
- Also confirmed by measurement that the scratch-voice file carries a full 42.0 s sound track.

## [2026-12-07] output | Name added to the end card
- The end card now reads "Made by K. Praveen Kumar · AI Implementation Intern assignment · Not an official Wylth ad". Both reel files re-rendered.
- The user said a sample of their voice should be in the reel. No audio file reached the project folder, so the real voiceover is still open.

## [2026-12-07] ingest | claude-animation-skills repo (style notes only)
- The user asked for the reel to be made "more interactive and amazing" using https://github.com/artemnovitckii/claude-animation-skills.
- Read: the repo README and the SKILL.md files for stick-figure, graph and breakdown.
- Not done, on purpose: the skills were not installed or run. They target macOS and Linux, and the installer downloads a headless browser, Node packages and about 1 GB of voice models. Running a third-party installer on the user's machine was left as the user's decision.
- Used: the written style notes, applied by hand. Recorded in `outputs/reel/README.md` rather than in the wiki, because they are about production, not about Wylth or the audience.

## [2026-12-07] output | The reel, second build (v2)
- Same script, words and timings as v1. Added camera motion, an opening tilt, nine whip transitions, impact shakes and flashes, a red-to-teal background shift at the turn, word-by-word captions in the caption band, glow, sound effects and a music bed.
- Saved: `outputs/reel/reel-v2-silent.mp4` and `reel-v2-scratch-voice.mp4`. 42.00 s, 1080 × 1920, 30 fps. v1 files kept.
- Faults found in preview and fixed before the full render: the glow washed out the calendar; one statement line sat outside the safe area; caption words overlapped while popping.
- Sound checked by measurement only. First pass had effects peaking at -2 dB and 65% of the energy below 200 Hz. Rebalanced to effects at -7 dB peak and 65% of energy between 200 and 2,000 Hz. While speaking, everything else sits 11.6 dB under the voice.
- Checked the finished file at 20 points.
- Still open: nobody has listened to it. A real voiceover. The pronunciation of "Wylth".

## [2026-12-07] ingest | paper-reel and fish-speech repos (read only)
- The user asked for a v3 video using https://github.com/haiderfarooq3/paper-reel and a voice from https://github.com/fishaudio/fish-speech.
- paper-reel: read the README, SKILL.md and references/style.md. It requires macOS. Not installed.
- fish-speech: read the README and the install page. Requirements stated there: S2-Pro at least 24 GB of GPU memory, Drama 3 at least 48 GB, Linux or WSL. This machine: GTX 1650 Ti with 4 GB, 7.4 GB RAM, Windows. Not installed, nothing downloaded.

## [2026-12-07] output | The reel, third build (v3, cut-paper)
- Same script, words and timings. New renderer `outputs/reel/render_paper.py`: textured paper shapes with shadows, a headline sign, four rubber stamps, a gauge, pinned notes and yarn, one caption scrap per spoken word, a new wall colour and a hard cut per voice line. No mascot.
- Saved: `outputs/reel/reel-v3-silent.mp4` and `reel-v3-scratch-voice.mp4`. 42.00 s, 1080 x 1920, 30 fps. v1 and v2 kept.
- Every sign, stamp and prop uses wording already in script v2 and facts already in the wiki. No new claims. The disclaimer line is on all twelve scenes.
- Faults found in preview and fixed before rendering: a stamp covering the notification text; props crowding the phone; caption words orphaned on a second page; the disclaimer unreadable on three light walls; bunting over the phone.
- Sound: new cue list for v3. Measured only: 42.0 s, peak -3.2 dB, everything else 9.5 dB under the voice.
- Checked the finished file at 21 points.
- Still open: the voice is the computer placeholder. A Fish Audio voice has to be made on their website by the user. Nobody has listened to the sound.

## [2026-12-07] build | Voice cloning set up
- The user supplied a 14.6 s recording of their own voice and asked for it to be cloned for the script. Asked first how they wanted it done; they chose installing a model on this laptop.
- Installed Chatterbox 0.1.7 (Resemble AI, MIT) with Python 3.11 and PyTorch 2.6.0 in `H:\AI-tools\chatterbox`, outside the project. Model: Chatterbox Turbo, 4.04 GB from Hugging Face, not gated.
- Estimate given before approval: 3 to 6 GB. Actual: about 10 GB, because a 4.5 GB graphics-card build of PyTorch failed on a locked file at the last step, most likely caused by the status check reading the folder at the same moment. The standard build was used instead. The user was told.
- The model's watermarking component failed to load (a missing support package). Installed the package and confirmed the watermarker loads. It was not bypassed.
- A rough word-check with Windows speech recognition was tried twice and was useless both times (confidence 0.10 on the sample, then a script fault). The words in the cloned clips are therefore unverified.

## [2026-12-07] output | The reel, fourth build (v4, cloned voice)
- Twelve lines generated in the cloned voice, about 13 s each on the processor. Total speech 33.3 s, 2.9 words a second.
- New: the voice is the clock. `make_timing.py` writes `timing-v4.json`; the renderer and the sound tools re-time every scene, effect and the music to it.
- Saved: `outputs/reel/reel-v4-my-voice.mp4` and `reel-v4-silent.mp4`.
- Added `.gitignore` so the voice sample and cloned clips are not published.
- Still open: nobody has listened. The pronunciation of "Wylth". Whether to disclose the cloned voice in the submission (recommended).

## [2026-12-07] review | The user listened to v4
- The user listened to `outputs/reel/reel-v4-my-voice.mp4` and said the cloned voice is good. This is the first time a person has heard any version of the reel's sound.
- v4 is therefore the version to submit unless the user says otherwise.
- Still open: publishing the project to GitHub for the submission link (the user said "not yet" earlier), and the unused 4.5 GB download in `H:\AI-tools\chatterbox`.

## [2026-12-07] build | 3D map of the brain
- The user asked to see a 3D view of the second brain. Added `build_brain_3d.py`, which reads every file, finds which files point to which, and writes `brain-3d.html`.
- The page is one file with no libraries and no internet needed: the layout and the 3D drawing are written in the page itself. Drag to turn, scroll to zoom, click a dot for its summary and its links, search by name, switch groups on and off.
- This is the equivalent of the "3D brain" step in Nate Herk's method, which the first build had left out.
- Checked in a browser: it draws, there are no script errors, and clicking a dot opens its details.
- Rebuild it after adding files: `python build_brain_3d.py`.

## [2026-12-07] build | .gitignore
- Wrote a full `.gitignore` and tested it on a throwaway copy of the project. Left out: the voice sample, the cloned clips, working audio, caches, and any future secrets or local settings.

## [2026-12-07] output | Published to GitHub
- The user asked for the project to be pushed to https://github.com/Praveen23-kk/second-brain-for--Wylth (public, empty before the push).
- Checked before publishing: 56 files, 69.8 MB, no voice files, no email addresses, phone numbers, local account paths or secrets.
- Commits use the account's GitHub no-reply address, set for this repository only, because the account does not show an email publicly and the machine's git settings held a personal one.
- The drive is exFAT, which git treats as unsafe by default. The exception was passed per command and no global git setting was changed.
- Verified after the push: the commit id on GitHub matches the local one, GitHub lists 56 files, none of them voice or private files, and the repository page loads.

## [2026-12-07] output | 3D map published with GitHub Pages
- The user asked for GitHub Pages to be turned on for the 3D view.
- Done by pushing a `gh-pages` branch that holds only `index.html` (a copy of `brain-3d.html`) and a `.nojekyll` file. GitHub switched Pages on for that branch by itself, so no account setting was changed by hand and no login or token was handled.
- Live at https://praveen23-kk.github.io/second-brain-for--Wylth/. Checked: the page returns HTTP 200, draws in a browser with no script errors, and shows 54 files and 296 links.
- The live page is a copy. After rebuilding `brain-3d.html`, the `gh-pages` branch has to be updated too or the live view goes stale.

## [2026-12-07] output | Screen recording of the 3D map added to the README
- The user supplied a 47-second screen recording of the 3D view and asked for it to be added to the README on GitHub.
- Looked through the recording first. Every frame showed the browser's tabs, address bar and bookmarks bar, which are personal and not needed. Cropped all of it out, leaving only the page. The silent audio track was dropped.
- GitHub does not play a video file from the repository inside a README, so two files were made: `assets/brain-3d-demo.gif` (14 seconds, 800 px wide, 5.2 MB), which plays in the README and links to the live view, and `assets/brain-3d-demo.mp4` (the full 47 seconds, 3.9 MB), linked beneath it.
- The original recording was not added to the project.

## [2026-12-07] lint | README now links the finished reel
- The front page listed where to find the index, the brief and the prompts, but not the reel itself. Added links to the finished reel, the notes on how it was made, and its script.
