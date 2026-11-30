---
marp: true
paginate: true
size: 16:9
title: Saathi, Round 2 pitch deck
style: |
  section { font-size: 21px; padding: 44px 60px; justify-content: flex-start; }
  h1 { font-size: 46px; }
  h2 { font-size: 32px; margin-bottom: 12px; }
  table { font-size: 16px; }
  li { margin: 2px 0; }
---

<!-- Export to PDF: npx @marp-team/marp-cli@4.0.3 pitch/PITCH_DECK.md --pdf --allow-local-files -->

# Saathi · साथी

### A voice guide that helps India's elders use any app on their own, in their own language.

Saathi talks the user through each screen and rings the spot to tap. **She makes every tap. Saathi stops before money moves.**

**Try it now:** https://saathi-wispr.vercel.app · train booking in Hindi and Marathi, no install, no login

<!-- The demo is an IRCTC-style flow. It is not affiliated with IRCTC. Nothing is booked or paid. -->

---

## Apps run daily life in India, but they were built for the young

Elders in their 60s and 70s now need one phone for train tickets, electricity bills, UPI, pensions and video calls. Most get stuck one screen in.

- **The screen is hard to read.** Buttons are small, labels are in English, and many elders don't read English.
- **Help is remote and blind.** A son says "click the green button on the top right" over a bad line. Neither of them sees the same screen.
- **Help is risky.** With no family around, the phone goes to a neighbour, an agent or a stranger, often with the password and OTP. Many scams start this way.
- **Nobody learns.** The child does the task, so next month the elder waits again.

**A task that takes minutes takes days, and the phone leaves the elder's hand.**

---

## Shanta ji, 67, Pune

**She needs a train ticket to Mumbai to visit her daughter.**

- She speaks Marathi and Hindi, reads English slowly, and gets nervous typing.
- Her son Rahul lives abroad. Her daughter works all week in Mumbai.
- Calling them every time feels like a burden, so tasks wait for the weekend.
- The booking app opens to a dozen fields and a login.

**What she already does well is talk.** Saathi gives her a patient helper in her language, any day of the week, and the phone stays in her hand.

---

## Saathi guides. It never drives.

Saathi sits on top of an app and holds a spoken conversation, one step at a time.

1. **She says the goal.** "पुणे से मुंबई कल की टिकट चाहिए"
2. **Saathi reads it back.** "पुणे से मुंबई, कल 30 नवंबर। सही है?"
3. **Saathi rings the next spot and says it slowly.** "अब नीचे नारंगी Search Trains बटन दबाइए।"
4. **She taps and types, herself.** Saathi waits, then gives the next step.
5. **She can cut in any time.** "रुको" stops Saathi, "फिर से बोलो" repeats, "धीरे बोलो" slows down.
6. **At passwords, OTPs and payment, Saathi steps back.** The mic turns off, and Saathi tells her to type it herself and never to share an OTP, not even with Saathi.

**Agents that tap for you are exactly what scammers imitate.** Saathi teaches instead. After a few sessions, she needs fewer prompts.

---

## The prototype works today, end to end

**Train booking in Hindi and Marathi: 22 guided steps, 41 recorded voice lines per language.**

| Stage | Saathi | Shanta |
|---|---|---|
| Trip | Hears "Pune to Mumbai, tomorrow" and reads it back | Says "हाँ, सही है" |
| Search and results | Rings Search, sums up three trains in one sentence, suggests one | Taps, then picks a train and a class |
| Login | **Turns the mic off** and asks her to type her own password | Types it |
| Passenger | Rings each field, says what goes in it, reads the name back | Types name and age, picks gender, seat, insurance |
| Review and captcha | Reads the booking back, keeps the mic off for the captcha | Confirms, types the captcha |
| Payment | **Stops.** Offers to send the details to Rahul on WhatsApp first | Pays herself, or asks family |

It recovers from silence, mumbles, a spoken OTP, wrong taps and the ◁ back button. A real-voice mode uses the browser's speech recognition. It runs from a static page with no keys: https://saathi-wispr.vercel.app

---

## Every turn runs one loop

**Listen, understand, decide, guide, check. The same loop works on every app and in every language.**

| Stage | What Saathi does | Prototype today | Full build (planned) |
|---|---|---|---|
| Listen | Opens the mic only after it asks a question | Browser speech recognition, or tap answers | Our speech-to-text chain: Sarvam, Deepgram, Cartesia |
| Understand | Turns speech into the goal and its details ("पूना" is Pune) | Rule matcher: 30 of 30 real transcripts right | Same rules, plus an optional LLM for slot filling |
| Decide | Picks the single next step | A table of steps with `sensitive` and `critical` flags | Same table per app, plus a code guard |
| Guide | Says the step slowly and rings the exact button | Pre-recorded clips at 0.85× speed, ring on screen | Streaming text-to-speech, Android overlay |
| Check | Reads back key values and recovers from mistakes | Read-backs and recovery lines | Same, plus screen checks |

**The AI never chooses the next screen.** It only turns speech into values like "from", "to" and "date".

---

## Safety lives in code, not in a prompt

**Saathi never taps, types or submits. It never touches money or secrets.**

In the prototype today:
- **The mic is off on secret screens.** Login, captcha and payment steps are flagged `sensitive`, and the mic can't open there.
- **Payment is a hard stop.** The payment step is flagged `critical`. Saathi stops, explains why, and hands control back.
- **Spoken numbers are refused.** If she reads out an OTP, Saathi says "ये नंबर मुझे मत बताइए", and the log shows it masked. The check catches numbers spoken as words ("चार पाँच आठ दो"), because speech-to-text returns them that way.
- **Saathi says its limits out loud.** "मैं कभी PIN या OTP नहीं पूछूँगी।"

Planned for the full build: a server that refuses audio on sensitive steps, a guard that forces `stop` after every AI call, and a test that runs an AI stub which always says "go ahead" and asserts the flow still stops at payment.

---

## Privacy the user can see

**The prototype sends nothing to a server.** Its voice is pre-recorded. Real-voice mode uses the browser's own speech service, and the page says so before the mic opens.

Our rules for the full build:
- **No voice recordings are stored.** The server will have no code path that writes audio.
- **Saathi listens only right after it asks.** A mic pill shows the real mic state at all times.
- **Transcripts stay in memory for the session.** A "delete my data" button clears them, and Saathi confirms out loud.
- **Every company that hears the user's voice is named on screen**, with what it does with the audio. We opt out of model training wherever a provider allows it.

**What we won't claim:** that providers keep nothing, that data never leaves India, or legal compliance we haven't audited.

---

## No single company can switch Saathi off

**Every external service has a fallback, and the prototype already runs with none of them.**

| Layer | First choice | Fallback | With no service at all |
|---|---|---|---|
| Speech to text | Sarvam `saaras:v4` or Deepgram Nova-3 (India endpoint) | Cartesia Ink | Browser speech recognition, plus tap answers |
| Understanding | Rule matcher | LLM for slot filling, only if a key is set | Rule matcher alone |
| Saathi's voice | Sarvam `bulbul:v4-flash` | Cartesia Sonic | Pre-recorded clips of every line, in the repo |
| Flow and safety | Our own step table and guard | None needed | Runs in the browser |

**If a provider raises prices or goes down,** we change the order of the chain. That is a config change, not a rewrite. **Adding a language** means new lines, clips and word lists, not new code.

**Estimated cost:** about ₹5 for a 4-minute guided task on Sarvam's public pricing. The mic streams only after a question, which keeps cost and data low.

---

## Who it's for, and how many

**Primary users:** Indians in their 60s and 70s who own an Android phone and are more at home in an Indian language than in English. Many live apart from their children.

**Secondary users:** their adult children, who do these tasks for them today, remotely and with difficulty.

| Group | Size | Source |
|---|---|---|
| Indians aged 60+ (2022) | about 149 million | India Ageing Report 2023 (UNFPA) |
| ...with smartphone access (42% to 45%) | **about 60 million** | NSS Telecom Survey 2025 |
| Year-one target | **1,000 users** | Senior citizens' associations in Pune and Nagpur |

India's 60+ share is projected to pass 20% of the population by 2050 (UNFPA). The full product targets 10+ Indian languages, so most of these 60 million can use Saathi in their mother tongue.

---

## Why Saathi, and not what exists today

| Option today | What goes wrong | Saathi |
|---|---|---|
| Call a son or daughter | Blind instructions, days of waiting | Sees the screen she sees, any time |
| Ask an agent or neighbour | The phone, password and OTP leave her hand | The phone stays with her. Saathi refuses to hear secrets |
| Voice assistants | English first, fast speech, can't see the screen | Knows the screen, guides step by step, Indian languages first |
| Agents that tap for you | Take over the phone, like scammers do | She taps everything. Saathi can't move money |
| "Simple mode" launchers | Change only the home screen | Guides inside the real apps |

**Our edge is trust.** Families will allow a helper on a parent's phone only if it provably can't move money. Saathi is built around that one promise.

---

## Launch: where elders already gather

**Pilot, months 0 to 2: 30 elders in Pune and Nagpur.**
- Recruit through senior citizens' associations (ज्येष्ठ नागरिक संघ) with a demo at their regular meetings.
- Four guided sessions each over two weeks: a train booking up to payment, and a WhatsApp voice note.
- Each elder first tries the booking alone, so we have a baseline.

**First 1,000 users, months 3 to 12, across Maharashtra.**
- One trained volunteer per association installs Saathi and runs a monthly phone-help session.
- Adult children get a WhatsApp-shareable link and a one-page setup guide, with the safety promise up front.
- Next tasks, as elders ask: UPI, electricity bill, gas booking, pension life certificate.

**Then:** partners who already reach elders (pharmacies, bank branches, senior centres), and new states in their own languages. Saathi stays free for elders. Revenue comes from a family plan and from institutions that want fewer elders stuck at their counters. We test both in the pilot.

---

## How we'll know it works

**Pilot targets. These are goals, not results yet.**

1. **At least 70%** of tasks finished without human help.
2. **30 days later, at least half** say they booked or messaged without asking family. We check by phone call and usage logs.
3. **Median task time under 15 minutes,** against days of waiting today.
4. **In the last session, at least half** finish the booking with Saathi switched off.
5. **Zero** OTP, PIN or password text in any log or model request.

**The real measure:** the phone stays in her hand, and nobody else sees her OTP.

---

## Risks we've already tested or planned for

| Risk | What we found or plan |
|---|---|
| Speech-to-text mishears elders, especially one-word answers. A bare "हाँ" came back empty in our test | Questions that invite longer answers, a read-back for every value, and tap answers the moment Saathi doesn't understand |
| Voice "stop" is unreliable in Marathi. "थांबा" came back as "Thumba" | A big stop button is the guarantee. Voice stop is a convenience |
| Apps update and move their buttons | Find buttons by label, not position, and re-plan when the expected screen doesn't appear |
| Families refuse screen access because scammers abuse it | Never tap, never read OTPs or SMS, stop at payment, and say so out loud at setup |
| Google Play may reject accessibility use | Declare Saathi as an accessibility tool. Ship the pilot as a direct install if review fails |

---

# Saathi guides, never pays.

- **Problem:** India's elders are stuck on apps built for the young, and today's help costs them days and puts their money at risk.
- **Solution:** a voice guide for any app, in 10+ Indian languages. It shows the next tap, lets her make it, and stops at money and secrets.
- **Built:** train booking in Hindi and Marathi, 22 steps, live at https://saathi-wispr.vercel.app
- **Users:** about 60 million smartphone owners aged 60+, starting with 1,000 in Pune and Nagpur.

**Repo:** https://github.com/anshulLuhsna/saathi · **Demo video:** `<youtube-url>` · **Team:** `<names>`

---

## Sources

- India Ageing Report 2023, UNFPA India and IIPS: 60+ population of about 149 million (2022), and a projected share above 20% by 2050. https://india.unfpa.org/en/news/india-ageing-elderly-make-20-population-2050-unfpa-report
- NSS Comprehensive Modular Survey on Telecom 2025: smartphone access of 44.7% at ages 60 to 69 and 42% at 70+.
- Provider pricing, read 29 Nov 2026: Sarvam (https://docs.sarvam.ai/api/getting-started/pricing), Deepgram (https://deepgram.com/pricing), Cartesia (https://cartesia.ai/pricing).
- Measured by the team, 29 Nov 2026: speech-to-text results on Hindi and Marathi clips, one-word answer failures, and the 30-of-30 rule-matcher test. Details in `research/RECOMMENDATION.md`.
- The cost per task is an estimate from public pricing, assuming 1 minute of user speech and 2 minutes of Saathi speech.
