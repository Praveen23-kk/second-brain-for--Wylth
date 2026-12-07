# Reel script v2 — "You found out too late"

| | |
|---|---|
| **Hook used** | Candidate 1, "The notification", from [hooks-2026-12-07.md](hooks-2026-12-07.md) |
| **Target length** | 42 seconds (brief asks for 30–45) |
| **Production style** | Screen and text: animated mock screens, captions, voiceover. No camera, no actors |
| **Language** | English |
| **Format** | Vertical 9:16, 1080 × 1920, captions burned in |
| **Made with** | the `reel-script` skill, 7 December 2026 |
| **Replaces** | [reel-script-v1.md](reel-script-v1.md), after an independent check. Changes are listed at the bottom |

## Two rules that apply to every shot

1. **A small caption stays on screen from shot 1 to shot 13**, at the top of the safe area: "Illustrative mock-up · sample data · not an official Wylth ad". The main captions sit in the lower third, so the two never overlap. This replaces a long disclaimer on the end card, which nobody could read in two seconds.
2. **Mock screens show only what Wylth's site describes.** No invented buttons, alerts or notifications are shown as if they were product features. The word "Wylth" appears as plain text, not as a logo.

---

## Script

| # | Time | Beat | Visual | Spoken | On-screen text |
|---|---|---|---|---|---|
| 1 | 0:00–0:04 | Hook | First frame, already lit: a phone face-up on a dark desk showing one notification, "Redemption request received · Client A · ₹18,40,000". | "This is how you find out you've lost a client." | **You found out too late.** |
| 2 | 0:04–0:06 | Hook | Slow push in on the notification. It pulses once. | "A redemption request. No warning." | Redemption request. No warning. |
| 3 | 0:06–0:09 | Pain | The notification shrinks to a corner. A calendar flips backwards through several weeks. | "But the signs were there for weeks." | The signs were there for weeks. |
| 4 | 0:09–0:12.5 | Pain | Three plain lines from a transaction statement fade in, far apart, in small grey type: "SIP · Oct · not received", "SIP · Nov · not received", "Withdrawal · ₹2,00,000". Nothing highlights them. | "Missed SIPs. A big withdrawal. Nobody joined the dots." | Missed SIPs. A big withdrawal. Nobody joined the dots. |
| 5 | 0:12.5–0:15 | Turn | The three lines slide together and a line draws between them. The word "Wylth" types on above. | "Wylth joins them for you." | **Wylth** joins the dots. |
| 6 | 0:15–0:19 | Proof 1 | A mock client list titled "Clients by churn risk" re-sorts itself. One row, Client A, rises to the top with a score of 82 in red. | "Its churn predictor rates client risk, zero to a hundred." | Churn risk score: 0–100 |
| 7 | 0:19–0:22.5 | Proof 1 | Client A's row opens: "Risk 82 · Reason: 2 SIPs missed · Updated this week". Cut to an ordinary phone dial screen: "Calling Client A…". | "Updated weekly, with the reason. So you call first." | Updated weekly. With the reason. You call first. |
| 8 | 0:22.5–0:26 | Proof 2 | Five separate order slips fly into one cart icon. Counter reads "5 clients · 1 cart". A tick appears. | "Then place several clients' orders from one cart. Paperless." | Several clients. One cart. Paperless. |
| 9 | 0:26–0:29 | Proof 3 | A phone home screen. The label under an app icon flips from "Some Platform" to "Your Firm". The app opens to a splash screen with "Your Firm" on it. | "Your clients see your brand, on your app." | Your brand. Your app. |
| 10 | 0:29–0:31 | Close | Plain dark card. First line of text appears. | "Wylth promises never to run" | Wylth's promise: |
| 11 | 0:31–0:34 | Close | Same card. Second line appears beneath. | "its own mutual fund distribution business." | No mutual fund distribution business of its own. |
| 12 | 0:34–0:35.5 | Close | The first two lines dim. A third line lands larger. | "The clients are yours." | **The clients are yours.** |
| 13 | 0:35.5–0:39.5 | Close | The risk list from shot 6 again. This time a different client, Client D, is at the top, with "Risk 76 · Reason: large withdrawal" showing. | "Next time, see it coming. Ask Wylth for a demo." | Next time, see it coming. Request a demo → wylth.com |
| 14 | 0:39.5–0:42 | End card | Dark card, held for two and a half seconds. No voice. | — | wylth.com · Made by [your name] · AI Implementation Intern assignment · Not an official Wylth ad |

## Counts

| Measure | Value |
|---|---|
| Spoken words | 97 |
| Shots | 14 (13 voiced, 1 silent end card) |
| Runtime | 39.5 s of speech at about 2.5 words a second + 2.5 s end card = 42 s |
| Longest shot | 4 s (shots 1, 6 and 13) |
| Features shown | 3: churn predictor, cart, own-brand app |
| "Wylth" spoken | 3 times (shots 5, 10, 13) |
| Calls to action | 1 (shot 13) |

Words per shot: 10, 5, 7, 9, 5, 10, 9, 9, 8, 5, 6, 4, 10.

## Claims table

| Shot | Claim in the script | Source in the brain |
|---|---|---|
| 1–2 | A distributor can learn of a lost client only when the redemption arrives | `wiki/audience/pains.md`, pain 1 |
| 3 | Warning signs can precede the exit by weeks | `wiki/wylth/features.md`, Client Churn Predictor: can flag at-risk clients weeks before they leave |
| 4 | The signs include missed SIPs and large withdrawals | `wiki/wylth/features.md`, Client Churn Predictor: signals named |
| 5–6 | Wylth has a churn predictor that scores risk from 0 to 100 and segments clients by risk | `wiki/wylth/proof-points.md`, Numbers; `wiki/wylth/features.md`, Client Churn Predictor |
| 7 | The score is refreshed weekly | `wiki/wylth/proof-points.md`, Numbers |
| 7 | It comes with the reason | `wiki/wylth/features.md`, Client Churn Predictor, Detail |
| 7 | The distributor can reach out before a redemption request | `wiki/wylth/features.md`, Client Churn Predictor: flags before a request comes in. Wording allowed by `claims-guardrails.md`, rule 2 |
| 8 | Orders for several clients from one cart, paperless | `wiki/wylth/features.md`, MF Transaction Module |
| 9 | Clients see the distributor's brand on the distributor's own app | `wiki/wylth/features.md`, White label |
| 10–11 | Wylth commits never to run its own mutual fund distribution business | `wiki/wylth/brand-promise.md`, The promise |
| 12 | "The clients are yours" | `wiki/wylth/proof-points.md`, Lines from the site |
| 13 | Wylth offers a demo on request | `wiki/wylth/product-overview.md`, The facts: "Request Demo" |

Not claimed anywhere: any return, any income or AUM growth, any number of users, price, rating.

Invented for illustration and covered by the on-screen caption: "Client A", ₹18,40,000, ₹2,00,000, the score 82, "2 SIPs missed", "5 clients · 1 cart", "Your Firm", "Some Platform".

## Verification

### Objective checks

| Check | Result |
|---|---|
| Spoken words 80–110 | 97 ✔ |
| Runtime 30–45 s | 42 s ✔ |
| Visual and text hook on screen in the first 2 s | From the first frame ✔ |
| Spoken hook 15 words or fewer, complete by 0:06 | 15 words, 0:06 ✔ |
| Wylth named by 0:15 | 0:12.5 ✔ |
| No shot longer than 4 s | Longest is 4 s ✔ |
| Speaking rate per shot between 2.0 and 3.2 words a second | 2.0 to 2.7 ✔ |
| Two or three features | 3 ✔ |
| "Wylth" spoken twice or more, shown in text | 3 times, and in text ✔ |
| Every row has on-screen text | ✔ |
| Voice and caption say the same thing on every shot | ✔ |
| Exactly one call to action, and it is sourced | ✔ |
| Every claim resolves to the wiki | ✔ |
| Mock screens labelled on every shot | ✔ by the running caption |
| No invented product behaviour on mock screens | ✔ |
| Guardrails checklist | ✔ |

**Two guidelines missed:** the close is 25 words against the 12–20 in `wiki/craft/reel-structure.md`, and the turn is 5 words against 6–10. The extra words in the close come from stating the promise with "mutual fund" in it, as `brand-promise.md` requires. Accuracy was chosen over the word guideline. The turn is short because it is one plain sentence.

**Tight shot:** shot 7 shows two pictures in 3.5 seconds, the opened row and then the dial screen. It may need simplifying in the edit.

### Second independent check (of this version)

The same checker re-read this version. Its count matched (97 words, 42 s), it found every earlier finding fixed except the name placeholder, found nothing unsupported and no guardrail broken, and judged it ready to produce. It raised six small points, applied here without changing any spoken line:

- Shot 13 replayed the client already lost in shot 1 while the voice said "Next time". It now shows a different client.
- Shot 6's three risk groups were our own depiction. It is now a list sorted by risk, which is what the site describes.
- Shot 13 had no asset in the shot list. Added as E2.
- The running caption and the main captions shared the same area. They are now placed apart.
- The end card lacked the "not an official ad" line. Added.
- The cut between shots 11 and 12 moved half a second later to give the longer line more room.

### Subjective checks

| Check | Answer |
|---|---|
| Does the second sentence continue the hook's subject? | Yes. Shot 3 stays on the same lost client |
| Is the hook's question answered by the turn? | Yes. Shot 5 says who would have joined the dots |
| Would a distributor recognise their own day? | Likely for shots 1–4. This rests on Wylth's description of the problem, not on a distributor's word |
| Does anything sound like an advert? | Shots 10–11 are formal on purpose, because they state a promise that must be attributed to Wylth |
| Does the text alone tell the story with sound off? | Yes |

## Changes from v1

An independent checker read v1 with only the script, the guardrails and the wiki. It confirmed the word count, the timing arithmetic, the hook alignment and all three feature claims. It also found the following, all changed here.

| # | Finding | Change |
|---|---|---|
| 1 | Only one mock asset carried the "sample data" label. The risk card under the word "Wylth" had none | A caption now runs through shots 1–13 |
| 2 | "Ask Wylth for a demo" had no source in the brain | Confirmed on the site, recorded in a new raw note and in `product-overview.md` |
| 3 | The end card put about 20 words on screen for 2 seconds | Disclaimer moved to the running caption. End card shortened and held longer |
| 4 | Shot 2 needed 3.3 words a second | Hook given 6 seconds. The house limit that allowed 25 words in 5 seconds was wrong and has been corrected in the wiki and both skills |
| 5 | "No warning" was contradicted by three unread alerts in shot 4 | They are now plain statement lines that nothing highlights |
| 6 | The caption said "Nobody noticed" while the voice said "joined the dots" | Caption matches the voice |
| 7 | "A. Rao" was realistic, not obviously invented | Now "Client A" |
| 8 | Shot 12 showed a risk card as a lock-screen alert, which no source says Wylth sends, and "Stop finding out too late" read as certain | Now the in-app list, with "Next time, see it coming" |
| 9 | A "Call" button was drawn inside the Wylth card | Removed. The call is shown on an ordinary phone dial screen |
| 10 | Every row in the client list got a score, which says more than the site does | The list now sorts into risk groups, which the site does describe, and one row shows a score |
| 11 | The promise dropped "mutual fund" | Restored, and split across two shots to stay under 4 seconds |
| 12 | "Predictor scores" was a stumble when spoken, and "One cart" could be heard as "one card" straight after a card on screen | "rates client risk"; "Then place several clients' orders from one cart" |
| 13 | The reel opened on black, which fails as a cover image | Opens on the lit notification |
| 14 | The claims table had no row for the call to action and pointed one claim at the wrong page | Fixed |

## Shot list

Everything that has to be made. All of it is screen animation; nothing is filmed.

| # | Asset | Exact text on it |
|---|---|---|
| A | Phone, face-up, dark desk, lock-screen notification | "Redemption request received" / "Client A · ₹18,40,000" |
| B | Calendar flipping backwards | Month names only |
| C | Three statement lines in small grey type | "SIP · Oct · not received" / "SIP · Nov · not received" / "Withdrawal · ₹2,00,000" |
| D | The three lines joined by a drawn line, with a typed heading | "Wylth" |
| E | Mock client list that re-sorts, shot 6 | Title "Clients by churn risk" / rows "Client A" to "Client F" / "82" in red beside Client A, which moves to the top |
| E2 | The same list, shot 13 | Title "Clients by churn risk" / Client D at the top / "Risk 76 · Reason: large withdrawal" |
| F | Client A's row opened | "Risk 82" / "Reason: 2 SIPs missed" / "Updated this week" |
| G | Ordinary phone dial screen | "Calling Client A…" |
| H | Five order slips and a cart | Slips: "SIP", "Purchase", "Switch", "SIP", "Redeem" / counter "5 clients · 1 cart" / tick |
| I | Phone home screen with one app icon whose label flips, then a splash screen | "Some Platform" → "Your Firm" |
| J | Dark text card, three lines appearing in turn | "Wylth's promise:" / "No mutual fund distribution business of its own." / "The clients are yours." |
| K | End card | "wylth.com" / "Made by [your name] · AI Implementation Intern assignment" / "Not an official Wylth ad" |
| L | Running caption, shots 1–13, top of the safe area | "Illustrative mock-up · sample data · not an official Wylth ad" |
| M | Main captions, lower third, shots 1–9 and 13 | The last column of the script table. On shots 10–12 and 14 the card text is the caption, so no separate caption is added |
| N | Voiceover, one take, about 40 s | The "Spoken" column, 97 words |
| O | Sound | One notification chime on shot 1. Optional low music bed under the rest |

## Open before production

- **How "Wylth" is pronounced.** Nothing in the brain says. If it is said like "wealth", the on-screen spelling in shot 5 matters even more. Check one of Wylth's own videos before recording.
- **Voiceover:** your own voice, or a generated one. Your own is the stronger choice for a job application.
- **[your name]** on the end card needs filling in.
- **Recheck wylth.com on the day you send it**, in case the site wording has changed.
