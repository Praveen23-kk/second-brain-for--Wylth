---
name: hook-writer
description: Write aligned visual, spoken and text hook candidates for a short reel about Wylth, using Kallaway's rules. Use when the user asks to write hooks, wants hook options, or needs the opening of a reel. Does not write the rest of the script.
argument-hint: "[pain number or topic, optional]"
---

# hook-writer

**One job:** produce hook candidates for the first five seconds of a reel. Each candidate is three hooks that say the same thing: what is seen, what is said, and the text on screen.

**Not this skill's job:** the body of the reel. That is `reel-script`.

## Definition of done

A file at `outputs/hooks-YYYY-MM-DD.md` containing **four candidates** in this exact shape, followed by a recommendation:

```
### Candidate N — <short name>
- Pain: <number and name from wiki/audience/pains.md>
- Subject: <the one thing every viewer will be thinking about>
- Question planted: <the one question, in the viewer's words>
- Visual hook (0–2 s): <one sentence, what is on screen>
- Spoken hook: "<1–3 sentences>"  (<word count> words)
- Text hook: "<7 words or fewer>"
- Scroll-stop type: <which of Kallaway's four>
- Second sentence: "<the next line, proving it leads somewhere>"
- Claims used: <fact → wiki page, or "none">
```

## Steps

1. **Read first.** `wiki/craft/kallaway-hooks.md`, `wiki/audience/pains.md`, `wiki/audience/pain-to-feature-map.md`, `wiki/wylth/claims-guardrails.md`.
2. **Pick the pain.** Use the one the user names. If none, use pain 1 for two candidates and two other pains for the rest, so there is a real choice.
3. For each candidate, follow Kallaway's order:
   1. Name the **subject**. One concrete thing, not "your business" or "your life".
   2. Name the **question** to plant. Prefer disbelief: how did he know, how is that possible.
   3. Sketch the **visual** before writing words.
   4. Write the **spoken hook**. Fifth-grade words, active voice, one to three sentences.
   5. Gut check: one subject, one question. If not, rewrite the spoken hook.
   6. Write the **text hook** so it means the same as the spoken line without repeating it word for word.
   7. Write the **second sentence** to prove the hook leads into a script.
4. **Vary the candidates.** Use at least three different angles across the four, for example: a moment of loss, a question to the viewer, a surprising number, a before and after.
5. **Verify** (below). Fix and re-check until every candidate passes.
6. **Recommend one**, with the reason in two sentences, and name the runner-up.
7. Save the file, update `master-index.md`, append to `log.md`.

## Freedom level

High on wording and angle. This is a judgment task and stiff formulas make hooks sound generic. Strict on the checks.

## Verification

Run every candidate through both lists before showing anything. Print the results as a small table under the candidates.

**Objective checks (pass or fail)**
- [ ] Text hook is 7 words or fewer
- [ ] Spoken hook is 15 words or fewer and 1–3 sentences, so it can be said by the 6-second mark
- [ ] Visual hook is one sentence and is not "person talking to camera at a desk"
- [ ] Subject is a concrete noun phrase
- [ ] Any number or product fact appears in `wiki/wylth/proof-points.md` or `features.md`
- [ ] None of: guarantee, prevent, never lose, double, returns, a real person's name
- [ ] Any line about the churn predictor uses "flags", "warns" or "at risk". Never "knows", "predicts exactly" or "will redeem"

**Subjective checks (Kallaway's final audit, answer each in one line)**
- [ ] Am I clear on the subject?
- [ ] Am I clear on the question?
- [ ] Do visual, spoken and text all point at the same subject?
- [ ] Would I want to hear the second sentence?

**Alignment test:** cover two of the three hooks and read the third alone. Each one on its own should lead to the same subject. If one of them could belong to a different video, it fails.

## Feedback log (bike method)

After each run, ask the user what worked and what did not, and add a dated line here. Change the steps above when a lesson repeats.

- 2026-12-07 — Skill created. No runs yet.
- 2026-12-07 — Run 1. Four candidates saved to `outputs/hooks-2026-12-07.md`. Lesson from the run: a spoken hook about the churn predictor drifted into "already knows", and the banned-words check did not catch it because "knows" is not on the list. It was caught by rereading guardrail 2. Change made below.
- 2026-12-07 — Added to the objective checks: any line about the churn predictor must use "flags", "warns" or "at risk", never "knows", "predicts exactly" or "will redeem". User feedback on run 1: the user chose candidate 1.
- 2026-12-07 — Spoken-hook limit cut from 25 words to 15 after the script run showed 25 words cannot be said in the hook's time. Candidates 3 and 4 from run 1 are 18 words each and would need trimming before use.
