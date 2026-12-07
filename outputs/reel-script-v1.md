# Reel script v1 — "You found out too late"

| | |
|---|---|
| **Hook used** | Candidate 1, "The notification", from [hooks-2026-12-07.md](hooks-2026-12-07.md) |
| **Target length** | 40 seconds (brief asks for 30–45) |
| **Production style** | Screen and text: animated mock screens, captions, voiceover. No camera, no actors |
| **Language** | English |
| **Format** | Vertical 9:16, 1080 × 1920, captions burned in |
| **Made with** | the `reel-script` skill, first run, 7 December 2026 |

**Rule for every mock screen:** names, amounts and scores are invented. Each mock screen carries a small label, "Illustrative mock-up · sample data". The word "Wylth" appears as plain text, not as a logo.

---

## Script

| # | Time | Beat | Visual | Spoken | On-screen text |
|---|---|---|---|---|---|
| 1 | 0:00–0:03.5 | Hook | Black screen. A phone lying face-up lights up with one notification: "Redemption request received · A. Rao · ₹18,40,000". | "This is how you find out you've lost a client." | **You found out too late.** |
| 2 | 0:03.5–0:05 | Hook | Slow push in on the notification. It pulses once. | "A redemption request. No warning." | Redemption request. No warning. |
| 3 | 0:05–0:08 | Pain | The notification shrinks to a corner. A calendar flips backwards through six weeks. | "But the signs were there for weeks." | The signs were there for weeks. |
| 4 | 0:08–0:11.5 | Pain | Three small grey alerts appear one at a time, each marked unread: "SIP missed · Oct", "SIP missed · Nov", "Withdrawal · ₹2,00,000". | "Missed SIPs. A big withdrawal. Nobody joined the dots." | Missed SIPs. A big withdrawal. Nobody noticed. |
| 5 | 0:11.5–0:14 | Turn | The three alerts slide together and merge into one red card. The word "Wylth" types on above it. | "Wylth joins them for you." | **Wylth** joins the dots. |
| 6 | 0:14–0:18 | Proof 1 | A mock client list. A score counts up beside each name. A. Rao's row stops at 82 and turns red. | "Its churn predictor scores client risk, zero to a hundred." | Churn risk score: 0–100 |
| 7 | 0:18–0:21.5 | Proof 1 | The red row opens into a card: "Risk 82 · Reason: 2 SIPs missed · Updated this week". A finger taps "Call". | "Updated weekly, with the reason. So you call first." | Updated weekly. With the reason. You call first. |
| 8 | 0:21.5–0:24.5 | Proof 2 | Five separate order slips fly into one cart icon. Counter reads "5 clients · 1 cart". A tick appears. | "One cart. Orders for several clients. Paperless." | Several clients. One cart. Paperless. |
| 9 | 0:24.5–0:28.5 | Proof 3 | A phone home screen. The label under an app icon flips from "Some Platform" to "Your Firm". The app opens to a splash screen with "Your Firm" on it. | "And your clients see your brand, on your own app." | Your brand. Your app. |
| 10 | 0:28.5–0:32 | Close | Plain dark card. Text appears line by line. | "Wylth's promise: never to run its own distribution business." | Wylth's promise: no distribution business of its own. |
| 11 | 0:32–0:34 | Close | Same card. The last line lands larger. | "The clients are yours." | **The clients are yours.** |
| 12 | 0:34–0:38 | Close | Back to the phone from shot 1. This time it shows the red "Risk 82" card, weeks before any redemption. | "Stop finding out too late. Ask Wylth for a demo." | Stop finding out too late. Ask Wylth for a demo → wylth.com |
| 13 | 0:38–0:40 | End card | Dark card, held for two seconds. No voice. | — | wylth.com · Made by [your name] for the Wylth AI Implementation Intern assignment · Not an official Wylth advertisement · Screens are illustrative mock-ups |

## Counts

| Measure | Value |
|---|---|
| Spoken words | 95 |
| Shots | 13 (12 voiced, 1 silent end card) |
| Runtime at 2.5 words a second | 38 s of speech + 2 s end card = 40 s |
| Longest shot | 4 s (shots 6, 9 and 12) |
| Features shown | 3: churn predictor, cart, own-brand app |
| "Wylth" spoken | 3 times (shots 5, 10, 12) |
| Calls to action | 1 (shot 12) |

**Pacing note:** the hook is 15 words. To finish by 0:05 it has to be read briskly, at about 3 words a second. At the 2.5 pace used for the rest it ends at 0:06 and everything after moves one second later, giving 41 s. Both are inside the brief.

## Claims table

| Shot | Claim in the script | Source in the brain |
|---|---|---|
| 1–2 | A distributor can learn of a lost client only when the redemption arrives | `wiki/audience/pains.md`, pain 1 |
| 3–4 | Warning signs include missed SIPs and large withdrawals, and can precede the exit by weeks | `wiki/wylth/features.md`, Client Churn Predictor (signals named; flagged weeks before they leave) |
| 5–6 | Wylth has a churn predictor that scores risk from 0 to 100 | `wiki/wylth/proof-points.md`, Numbers; `wiki/wylth/features.md` |
| 7 | The score is refreshed weekly and comes with the reason | `wiki/wylth/proof-points.md`, Numbers |
| 7 | The distributor can reach out before a redemption request | `wiki/wylth/features.md`, Client Churn Predictor (flags before a request comes in); wording allowed by `claims-guardrails.md`, rule 2 |
| 8 | Orders for several clients from one cart | `wiki/wylth/features.md`, MF Transaction Module |
| 8 | Paperless | `wiki/wylth/features.md`, MF Transaction Module; `wiki/wylth/product-overview.md` |
| 9 | Clients see the distributor's brand on the distributor's own app | `wiki/wylth/features.md`, White label |
| 10 | Wylth commits never to run its own distribution business | `wiki/wylth/brand-promise.md`, The promise |
| 11 | "The clients are yours" | `wiki/wylth/proof-points.md`, Lines from the site |

Not claimed anywhere in the script: any return, any income or AUM growth, any number of users, price, rating.

## Verification

### Objective checks

| Check | Result |
|---|---|
| Spoken words 80–110 | 95 ✔ |
| Runtime 30–45 s | 40 s ✔ |
| Hook complete by 0:05 | ✔ at a brisk read. 0:06 at normal pace, see pacing note |
| Wylth named by 0:15 | 0:11.5 ✔ |
| No shot longer than 4 s | Longest is 4 s ✔ |
| Two or three features | 3 ✔ |
| "Wylth" spoken twice or more, shown in text | 3 times, and in text on shots 5, 10, 12, 13 ✔ |
| Every row has on-screen text | ✔ |
| Exactly one call to action | ✔ |
| Every claim resolves to the wiki | ✔ after one wiki update (see below) |
| Guardrails checklist | ✔ No "guarantee", "prevent", "never lose", "returns". No real person. Price and rating not used |

### Subjective checks

| Check | Answer |
|---|---|
| Does the second sentence continue the hook's subject? | Yes. Shot 3 stays on the same lost client and starts answering "could I have seen it?" |
| Is the hook's question answered by the turn? | Yes. Shot 5 says who would have seen it |
| Would a distributor recognise their own day? | Likely for shots 1–4. This rests on Wylth's description of the problem, not on a distributor's word |
| Does anything sound like an advert? | Shot 10 is the stiffest line. It is kept formal on purpose because it is a promise and must be stated as Wylth's |
| Does the text alone tell the story with sound off? | Yes. Reading only the last column gives: too late → signs were there → Wylth joins the dots → score → call first → one cart → your brand → clients are yours → demo |

### Fixes made during verification

1. **"Scores every client"** became "scores client risk". The site says the predictor segments the book by risk. It does not say in so many words that every client gets a score.
2. **"Fully paperless"** became "Paperless". The "100% paperless" wording on the site sits inside the animated demo widget, which the brain treats as not quotable.
3. **Sample names changed.** A realistic firm name in the brand shot could match a real distributor, so it is now "Your Firm".
4. **Wiki gap closed.** The script's "for weeks" relied on a line that was in `raw/` but not in the wiki. It was added to `wiki/wylth/features.md`.

## Shot list

Everything that has to be made. All of it is screen animation; nothing is filmed.

| # | Asset | Exact text on it |
|---|---|---|
| A | Phone, face-up, dark background, lock-screen notification | "Redemption request received" / "A. Rao · ₹18,40,000" / small label "sample data" |
| B | Calendar flipping back six weeks | Month names only |
| C | Three grey alert chips | "SIP missed · Oct" / "SIP missed · Nov" / "Withdrawal · ₹2,00,000" |
| D | Red merged card with typed heading | "Wylth" |
| E | Mock client list, 6 rows, scores counting up | Sample initials and scores: 12, 27, 9, 82 (red), 34, 18 / label "Illustrative mock-up · sample data" |
| F | Expanded risk card with button | "Risk 82" / "Reason: 2 SIPs missed" / "Updated this week" / button "Call" |
| G | Five order slips and a cart | Slips: "SIP", "Purchase", "Switch", "SIP", "Redeem" / counter "5 clients · 1 cart" / tick |
| H | Phone home screen with one app icon whose label flips, then a splash screen | "Some Platform" → "Your Firm" |
| I | Dark text card, two lines | "Wylth's promise: no distribution business of its own." / "The clients are yours." |
| J | Phone from asset A, now showing asset F's card | As F |
| K | End card | "wylth.com" / "Made by [your name] for the Wylth AI Implementation Intern assignment" / "Not an official Wylth advertisement" / "Screens are illustrative mock-ups" |
| L | Caption track | The last column of the script table, shot by shot |
| M | Voiceover, one take, about 38 s | The "Spoken" column, 95 words |
| N | Sound | One notification chime on shot 1. Optional low music bed under the rest |

## Open before production

- **Voiceover:** your own voice, or a generated one. Your own is the stronger choice for a job application.
- **[your name]** on the end card needs filling in.
- **Recheck wylth.com on the day you send it**, in case the site wording has changed.
