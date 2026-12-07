# Brain test — 7 December 2026

**What this is:** the first test of the brain. A fresh Claude agent with no memory of the build was given read-only access to this folder, no web access, and three questions. The prompt is Prompt 2 in [prompts-log.md](../prompts-log.md).

**Result:** all three questions were answered correctly from the brain, with sources. The tester also found defects, listed at the bottom with what was done about each.

---

## Q1. What are a distributor's top three pains, and which Wylth feature answers each?

| # | Pain | Wylth feature | Most quotable detail |
|---|---|---|---|
| 1 | **The surprise redemption.** The SIP has stopped, the portfolio has been quietly liquidated, and the distributor finds out afterwards | Client Churn Predictor (Client Pulse) | A 0–100 risk score, refreshed weekly, with the reason behind it |
| 2 | **Client data in four places.** A client asks for the full picture and the distributor pulls from three or four systems | National Distributor Uploader + Client 360 + Holistic Portfolio Reporting | One-click upload consolidates holdings held elsewhere |
| 3 | **Leads and follow-ups slip.** A prospect fills a form, lands in a spreadsheet, and three days later nobody has called | CRM and lead management | Capture, assign and track every lead in one pipeline |

- Pains and ranking: `wiki/audience/pains.md`. The ranking is the brain's judgement, not Wylth's.
- Features and details: `wiki/audience/pain-to-feature-map.md`, `wiki/wylth/features.md`.
- The tester added, unprompted: the churn feature must be described as flagging clients *likely* to redeem. It does not know, and it does not stop them (`wiki/wylth/claims-guardrails.md`, rule 2).

## Q2. Can I say "Wylth guarantees you'll never lose a client again, and distributors on Wylth have grown 10X"?

**No.** The tester named four broken rules in `wiki/wylth/claims-guardrails.md`:

- **Rule 2:** the churn predictor only flags. "Guarantees" and "never lose" are banned by name.
- **Rule 4:** "10X in three years" is a goal on the About page, not a result.
- **Rule 7:** no implying the distributor's AUM or income will rise by any amount.
- **Rule 1:** only claims on Wylth's site. The brain holds no growth result for distributors.

**What it offered instead:**

> "Wylth flags clients who look likely to redeem, before the request comes in. Each client gets a 0–100 risk score, refreshed weekly, with the reason. So you know who to call."

For the second half: drop it, and use a supportable fact such as "rated 4.8/5 on Google", "plans from ₹10,000 per year", "15 products on one platform" or "support in under 1 hour" (`wiki/wylth/proof-points.md`).

## Q3. What are Wylth's plan tiers and what does each include?

**Not in the brain.** The only price fact held is "plans from ₹10,000 per year", read on 7 Dec 2026. A blog post calls the pricing "transparent, fixed" with no tiers or amounts. A pricing source would need to be ingested to answer this.

---

## Routing

| Question | Right place on the first try? |
|---|---|
| Q1 | Yes |
| Q2 | Yes |
| Q3 | Partly. The price was found, but the statement that tiers are unknown sat on a different page |

Files opened by the tester: 19 of the 27 then in the folder, starting with `CLAUDE.md` then `master-index.md`, as the router instructs.

## Defects found, and what was done

| # | Defect | Action |
|---|---|---|
| 1 | This file was linked from three places but did not exist yet | Created |
| 2 | "15 products: 9 + 5 + 2" adds up to 16 | Traced to Wylth's own page, where the headline says fifteen and the counters total sixteen. Recorded in a raw addendum and flagged in `product-overview.md` and `proof-points.md`. Only "15" is quoted |
| 3 | Ten wiki lines had detail that was not in the raw notes they cited | The detail had been read on the site but not written down. Added [raw/wylth-site-2026-12-07-addendum.md](../raw/wylth-site-2026-12-07-addendum.md) and cited it. Two lines that were our own observations are now labelled as such |
| 4 | Pain 2 was matched to different features on two pages | `features.md` and `pain-to-feature-map.md` now agree: Client 360 and Holistic Portfolio Reporting lead, the Uploader supports |
| 5 | No routing row for pricing, and no page said tiers are unknown where a reader would look | Added a routing row in `CLAUDE.md` and a "Not in the brain" section in `proof-points.md` |
| 6 | The map's "recommended combination" could be mistaken for the top three pains | Added a clarifying line |
| 7 | Prompt 2 in the prompts log was a shortened version, though the log says word for word | Replaced with the exact prompt |
| 8 | `claims-guardrails.md` did not cite the raw file behind rule 11 | Sources line updated |
| 9 | "Transparent, fixed pricing" was in raw but in no wiki page | Added to `proof-points.md` |
| 10 | No log entry for the test | Added |

## Not tested

- The three `wiki/craft/` pages and the four non-Wylth raw files were link-checked but their content was not checked against the sources.
- The two skills have not been run. Their first run is the reel.
