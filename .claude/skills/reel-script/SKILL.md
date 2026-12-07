---
name: reel-script
description: Turn one chosen hook into a timed 30 to 45 second reel script about Wylth for mutual fund distributors, with a claims table and shot list. Use when the user asks to write the reel script or to script a hook. Needs a hook from hook-writer first.
argument-hint: "[candidate number from the hooks file]"
---

# reel-script

**One job:** take one approved hook and write the full reel as a timed, three-track script that someone could shoot or edit from directly.

**Not this skill's job:** inventing the hook. If no hook has been chosen, stop and ask the user to run `hook-writer` or pick a candidate.

## Definition of done

A file at `outputs/reel-script-vN.md` with these five parts, in this order:

1. **Header:** hook candidate used, target length, production style, language.
2. **Script table**, one row per shot:

   | Time | Visual | Spoken | On-screen text |
   |---|---|---|---|

3. **Counts:** spoken word count, number of shots, estimated runtime at 2.5 words a second.
4. **Claims table:** every factual claim in the script → the wiki page it comes from.
5. **Shot list:** numbered list of everything that has to be filmed, recorded, mocked up or generated, with on-screen text spelled out exactly.

## Steps

1. **Read first.** `wiki/craft/reel-structure.md`, `wiki/audience/pain-to-feature-map.md`, `wiki/wylth/features.md`, `wiki/wylth/proof-points.md`, `wiki/wylth/claims-guardrails.md`, and the chosen hook in `outputs/`.
2. **Confirm three things with the user if they are not already known:** production style (screen-and-text, talking head, or acted scene), language (English, Hindi or a mix), and whether the user appears on camera. These change the script, so do not guess.
3. **Lay out the five beats** from `reel-structure.md`: hook 0–6 s, pain 6–12 s, turn 12–15 s, proof 15–33 s, close 33–42 s.
4. **Copy the hook in unchanged.** Its second sentence becomes the first line of the pain beat.
5. **Write the proof beat** from the pain-to-feature map: two or three features, one sentence each, each with a before → after visual. The first feature must be the one that answers the hook's pain.
6. **Write the close:** one trust line, then one call to action.
7. **Write on-screen text for every row.** It should carry the meaning with the sound off.
8. **Verify** (below). Fix and re-check until it passes.
9. Save as the next version number. Never overwrite an earlier version. Update `master-index.md`, append to `log.md`.

## Freedom level

Low on structure: timings, word count, the table format and the claims rules are fixed. Free on phrasing, as long as it sounds like a person talking to another business owner.

## Verification

**Objective checks (pass or fail, show the numbers)**
- [ ] Spoken words: 80–110
- [ ] Estimated runtime: 30–45 s
- [ ] Visual and text hook on screen from the first frame. Spoken hook complete by 0:06. Wylth named by 0:15
- [ ] No shot longer than 4 seconds
- [ ] Speaking rate on every voiced shot is between 2.0 and 3.2 words a second
- [ ] Voice and on-screen text say the same thing on every shot
- [ ] A label saying the screens are illustrative is on screen for every mock shot, not only on the end card
- [ ] No mock screen shows a button, alert or notification that the wiki does not describe as a Wylth feature
- [ ] The call to action is something the wiki says Wylth offers
- [ ] No sample name or firm name could be mistaken for a real one
- [ ] Two or three features, no more
- [ ] "Wylth" spoken at least twice and shown in text at least once
- [ ] Every row has on-screen text
- [ ] Exactly one call to action
- [ ] Every claim in the claims table resolves to a line in the wiki
- [ ] Passes every item in the `claims-guardrails.md` checklist

**Subjective checks (answer each in one line)**
- [ ] Does the second sentence continue the hook's subject?
- [ ] Is the hook's question answered by the turn?
- [ ] Would a distributor recognise their own day in the pain beat?
- [ ] Read aloud at normal speed: does anything sound like an advert?
- [ ] With the sound off, does the on-screen text alone tell the story?

**Second reader (required):** hand a fresh agent only the script, `claims-guardrails.md` and read access to the wiki. Tell it to ignore the script's own verification section, recount the words, and trace every statement in the Spoken, On-screen text and Visual columns to a wiki line. Fix what it finds and save the result as a new version. If no second agent is available, say so in the output and mark the script as not independently checked.

## Feedback log (bike method)

After each run, ask the user what worked and what did not, and add a dated line here. Change the steps above when a lesson repeats.

- 2026-12-07 — Skill created. No runs yet.
- 2026-12-07 — Run 1 produced `outputs/reel-script-v1.md`. The author's own checks passed it. The second reader then found 14 problems, saved as `outputs/reel-script-v2.md`. Lessons, each now a check above:
  - The author checked the spoken words against the wiki but not the pictures. Mock screens had an invented "Call" button and an invented lock-screen alert. Checks now cover the Visual column.
  - The "sample data" label was promised in a header and then left off most assets. It is now a per-shot check.
  - The call to action was never traced to a source. It is now a check.
  - The 5-second hook limit could not be met at a natural pace. Changed to 6 seconds, with a per-shot speaking-rate check.
  - Voice and caption drifted apart on one shot. Now a check.
- 2026-12-07 — The second reader is the step that earned its place. Keep it mandatory, not "when available". User feedback on run 1: pending.
