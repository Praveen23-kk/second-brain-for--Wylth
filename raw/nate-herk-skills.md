# Nate Herk — "How to Build Codex Skills Better than 99% of People"

- **URL:** https://www.youtube.com/watch?v=9KOtMsZ9I28
- **Channel:** Nate Herk | AI Automation
- **Published:** 19 September 2026 · **Length:** 27:04
- **Read on:** 2026-12-07, from the video's own auto-generated transcript on YouTube
- **Note:** recorded in Codex. A skill is the same thing in Claude Code: a folder with a `SKILL.md` file.

## What a skill is

- His analogy: a chef's recipe. The output is the dish you want, the skill is the recipe that lets someone else produce the same dish every time.
- A skill is a markdown file. It can be one prompt or a long multi-step process.
- Use one whenever you want to codify a process so you can delegate it and get consistent output.

## File anatomy

- `SKILL.md` has two parts, separated by lines of three dashes:
  1. **YAML front matter**: the name and a description saying when to use the skill. Other fields are possible, such as an argument hint.
  2. **Instructions**: the body.
- The agent first matches a request to a skill using the front matter, then reads the full body.

## The six steps

### 1. Reverse engineer the output
- Start from a finished example you already like, the "definition of done", and work backwards to the recipe.
- His warning example: ask for "chicken" and you may get a sandwich when you wanted chicken parmesan.
- Easier path: do the task once by hand or with the agent, get a good output, then say "turn that into a skill".

### 2. One job, one trigger
- A skill should do one specific job. Not "run the marketing team".
- Break a role into a tree: trunks, branches, leaves. Each leaf task becomes a skill. Skills can be chained later.
- One job allows one clear trigger, so the agent invokes it reliably without a slash command.

### 3. Choose the freedom level
- Place the task on a spectrum from deterministic (rules, same steps every time) to judgment-based.
- Deterministic task: write strict numbered steps.
- Judgment task: describe what good looks like and leave room to think. Over-specifying makes the output generic.

### 4. Build verification loops
- He calls this the most important step. The agent that makes the output, or a second agent, checks it against the standard and revises before you see it.
- Two kinds of check:
  - **Objective**: provable. Counts, limits, "every fact double-checked".
  - **Subjective**: judgment. Tell the agent what good looks and feels like so it can act as a judge.
- Rule of thumb: ask what you would check before approving a human's work, and write that down as the verification.

### 5. Walk it down the models
- Build on a strong model, then rerun the skill on cheaper models and lower effort settings. Keep the cheapest one that still meets the standard.

### 6. The bike method
- A skill is never finished. After each run, say what was good and bad and tell the agent to update the skill.
- Like teaching a child to ride: close supervision first, then remove supports as trust grows, but keep guardrails.
- If you fix an output by hand without updating the skill, you will make the same fix next time.

## His worked example

A skill that turns one of his YouTube videos into a long X article. He built it from articles he had made by hand, says it has been revised 25 or more times, and shows feedback such as badly cropped screenshots being fed back into the skill file.
