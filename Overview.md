# Saathi: overview

Read this first. It says what Saathi is, who it is for, and what it must never do. When a design or code choice is unclear, decide it using this file. The detailed research and build decisions are in [research/RECOMMENDATION.md](research/RECOMMENDATION.md).

## In one line

Saathi is a voice guide that sits on top of an elder's phone. It explains the current screen in their own language, one step at a time, and highlights where to tap. It never taps, types or submits anything for them; the user makes every tap.

## The problem

Older people in India get handed a smartphone and told to use it for everything: video calls with grandkids, paying the electricity bill on UPI, booking a train ticket, checking a pension. The apps aren't built for them:

- Buttons are small.
- Labels are in English.
- Every update moves things around.

They get stuck one screen in. Then they give up or wait for someone to help.

Help today means a phone call to a son or daughter. The child says "click the green button on the top right" over a bad line, and neither of them can see the same screen. When no one is around, the task doesn't get done. Or the elder asks a neighbour, an agent or a stranger and hands over the phone, often with the password and OTP. That is how many scams start. The elder also never learns the steps, so next month they wait again.

## Who it is for

**Primary users.** Parents and grandparents in their 60s and 70s, in cities and small towns. Many live apart from their children. They have Android phones and speak Hindi, Marathi or English. Many can't read the screen comfortably, may not read English at all, and get nervous typing. They hit this problem every day.

**Secondary users.** Their adult children, who do these tasks for them today, remotely and with difficulty.

**The persona to design for.** A 68-year-old woman in Pune who needs a train ticket. Today she waits, sometimes for days, for her son to come home.

**How many people.**

| Group | Size | Source |
|---|---|---|
| Indians aged 60+ (2022) | ~149 million | India Ageing Report 2023 |
| Of those, with smartphone access (42–45%) | ~60 million | NSS telecom survey 2025 |
| Of those, with Hindi or Marathi as mother tongue (~half) | ~30 million (ceiling) | Census 2011 |
| Year-one target | 1,000 users | Pune and Nagpur senior citizens' associations |

The people whose day really changes are the ones who still hand their phone to family for bookings and payments. No survey counts them, so the pilot will measure it.

## Why voice comes first

Talking is the one thing these users already do confidently. It is also how they ask their kids for help today. So the product copies that: someone patient explaining the screen in their language, as many times as they need, without making them feel slow.

## How Saathi behaves

1. The user presses one big button and states the goal in their own language, for example "mujhe beti ko video call karna hai" or "Mujhe Pune se Nagpur ki ticket karni hai."
2. Saathi reads what is on the screen right now and works out the **next single step**.
3. It highlights that button and says it slowly, in plain words: "neeche hara button dikh raha hai? Usse dabaiye."
4. It **waits** until the screen changes, checks the user landed in the right place, then moves on.
5. If the user taps the wrong thing, Saathi notices and guides them back, for example by telling them to press the phone's own back button. It never navigates for them.
6. The user can interrupt at any time: "ruko" (stop), "phir se bolo" (say it again), "dheere bolo" (slower).
7. On sensitive steps, Saathi tells the user what to check and warns them if something looks like a scam. The user types their own password and makes the payment.

Over a few sessions the user should need fewer prompts and stop waiting for anyone. Saathi teaches; it does not do the task for them.

## Non-negotiables

Never trade these away for a smoother demo or a feature.

- **Guide, don't drive.** The user makes every tap. Saathi points and explains.
- **Never touch money or secrets.** Saathi never taps anything, and that includes pay, send and OTP. It never reads OTPs or SMS, and it stops on payment screens. Enforce this in code, not in a prompt.
- **Stay off secret fields.** No OTP, PIN or password text may ever appear in logs or model requests. Mute the mic on those fields.
- **Say it out loud.** Saathi states these limits aloud during setup, so families can trust it. Scammers use the same phone permissions to take over phones.
- **Use the user's language and pace.** Hindi and Marathi come first, English is supported. Speech is slow, short and repeatable.
- **Recover well.** Assume mumbles, wrong taps and one-word answers. Offer a big tap fallback whenever voice fails.
- **Find buttons by label, not position.** When the expected screen doesn't appear, re-plan from what is actually on screen.

## Impact and how we measure it

**What changes.** The phone stays in the elder's hand, and no one else sees their OTP. A task that took days of waiting takes minutes. A Marathi speaker gets the same help in Marathi. Each task done without a handover is one less chance of fraud.

**Pilot.** 30 elders in Pune and Nagpur, 4 guided sessions each over 2 weeks. The tasks are an IRCTC booking up to payment and a WhatsApp voice note. Before session 1, each elder tries the IRCTC task alone as a baseline.

Targets (not results yet):

1. At least 70% of tasks completed without human help.
2. 30 days later, at least half say they booked or messaged without asking family. Checked by phone call and usage logs.
3. Median task time under 15 minutes, compared with days of waiting today.
4. In the last session, at least half finish the IRCTC task with Saathi switched off. Near zero can do this at baseline.
5. Zero OTP, PIN or password text in logs or model requests.

## Main risks

| Risk | Mitigation |
|---|---|
| The full product depends on Android accessibility and on app layouts we don't control. IRCTC or WhatsApp updates move buttons, banking apps block screen reading, and Google Play may reject accessibility use that isn't for people with disabilities. | Target labels, not screen positions. Re-plan when the expected screen doesn't appear. Declare Saathi as an accessibility tool. Ship the pilot as a direct APK if Play review fails. |
| Trust: families may refuse the permission because scammers abuse it. | Never tap, never read OTPs or SMS, stop on payment screens, and say all this aloud before setup. |

## Long-term vision vs. what we're building now

**Long-term vision (from round 1).** An Android accessibility overlay that guides elders through any app: WhatsApp, UPI, IRCTC, pension portals.

**Round 2 prototype (due 30 Nov 2026, 23:59 IST).** A working demo of one flow, not the full product:

- A mock IRCTC-style train booking web app inside a phone frame, with Saathi as a voice overlay.
- Hindi and Marathi.
- It covers search, train choice, passenger details and review, then stops at payment.
- It must start with `docker compose up` and no API keys. Without keys it falls back to recorded audio and a rule-based parser.
- It uses no IRCTC logo and carries a "demo, not affiliated with IRCTC" label.

Architecture, voice stack and guardrail decisions are in [research/RECOMMENDATION.md](research/RECOMMENDATION.md). The script and screens are in [design/](design/).
