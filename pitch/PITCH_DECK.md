---
marp: true
paginate: true
size: 16:9
title: Saathi — Round 2 pitch deck
---

<!-- Export to PDF: npx @marp-team/marp-cli@4.0.3 PITCH_DECK.md --pdf --allow-local-files -->

# Saathi

### A voice AI agent that helps India's elders get tasks done on any app, in their own language.

**Saathi listens, understands, and talks the user through each screen. The user taps. Saathi stops before money moves.**

**Vision:** any app, 10+ widely spoken Indian languages · **Round 2 prototype:** IRCTC-style train booking (demo, not affiliated with IRCTC), in Hindi and Marathi

`docker compose up` · runs with no API keys

---

## 1 · The problem

**Phones now run daily life in India, but the apps were built for the young.**

Elders in their 60s and 70s are told to use one phone for everything: train tickets, electricity bills, UPI, pensions, video calls. They get stuck one screen in.

- **Small buttons and English labels.** Many elders can't read the screen comfortably, and many don't read English at all.
- **Every update moves things.** What they learned last month no longer applies.
- **Help is remote and blind.** A son says "click the green button on the top right" over a bad line. Neither can see the same screen.
- **Help is risky.** With no family around, the elder hands the phone to a neighbour, an agent or a stranger, often with the password and OTP. That is how many scams start.
- **Nobody learns.** The child does the task, so next month the elder waits again.

**The result: tasks that take minutes take days, and the phone leaves the elder's hand.**

---

## 2 · The person we design for

**Shanta ji, 70 year old grandmother from Amravati, a tier-2 city in Maharashtra. She needs a train ticket to Mumbai to visit her daughter.**

- She speaks Marathi, reads English slowly, and gets nervous typing.
- Her son lives in the US. Her daughter works in Mumbai and is busy at the office all week.
- Calling them every time feels like a burden, so tasks wait for the weekend.
- The booking app opens to twelve fields and a login. On a call, neither of them can see the same screen.

**What she already does well: she talks.** Saathi gives her a patient helper in Marathi, any day of the week, and the phone stays in her hand.

---

## 3 · The solution

**Saathi is a general voice AI agent that sits on top of any app. It holds a spoken conversation in the user's language and guides them through the task, one step at a time.**

**One agent, many apps:** train tickets, UPI payments, electricity bills, pension portals, WhatsApp. Here is how it works on a train booking, the prototype task:

1. **She presses one big button and says the goal:** "पुणे से मुंबई, कल की टिकट चाहिए".
2. **Saathi reads it back** for confirmation: "पुणे से मुंबई, कल। सही है?"
3. **Saathi highlights the next button and says it slowly:** "अब नीचे नारंगी Search Trains बटन दबाइए।"
4. **She taps.** Saathi waits for the screen to change, checks she landed in the right place, then moves on.
5. **She can interrupt any time:** "रुको" (stop), "फिर से बोलो" (say it again), "धीरे बोलो" (slower).
6. **On passwords, OTPs and payment, Saathi steps back.** It mutes the mic, tells her to type it herself, and warns her never to share an OTP, not even with Saathi.

**Saathi is a teacher, not an autopilot.** Over a few sessions she needs fewer prompts and stops waiting for anyone.

---

## 3b · How the agent works

**Every turn runs the same loop, on every app and in every language: listen, understand, decide, guide, check.**

| Stage | What the agent does | Built with |
|---|---|---|
| **Listen** | Opens the mic only after it asks a question, and streams speech to speech-to-text | Browser mic, listening window, Sarvam / Deepgram / Cartesia speech-to-text |
| **Understand** | Turns free speech into the user's goal and the details the task needs. In the prototype, "पुणे से मुंबई कल की टिकट" becomes from, to and date. It handles mixed languages, number words and alternate names ("पूना" → Pune) | Rule parser first, LLM for slot filling when a key is set |
| **Decide** | Works out the single next step from the current screen and what is still missing | A task flow for each app (train booking in the prototype), with a code guard on every critical step |
| **Guide** | Says the next step slowly in the user's language and highlights the exact button | Sarvam / Cartesia text-to-speech at slow pace, on-screen spotlight |
| **Check** | Waits for the tap, confirms the user landed on the right screen, reads back costly values, and recovers from mumbles and wrong taps | Read-back prompts, retry lines, tap chips as a fallback |

**Built for elders:** the user can interrupt at any time ("रुको", "फिर से बोलो", "धीरे बोलो"). Every voice question has a big tap fallback. The agent never moves faster than the user.

**An agent that guides, not one that drives.** Agents that click for you are exactly what scammers imitate. Saathi's intelligence goes into understanding and explaining. The user does every tap.

---

## 4 · Round 2 prototype: railway ticket booking

**We chose train booking for the demo because it's one of the hardest everyday tasks for elders: many screens, a login, a form and a payment.**

**One complete flow, working end to end: search → pick train → login → passenger details → review → stop at payment.**

| Step | What Saathi does | What the user does |
|---|---|---|
| Trip | Hears "Pune se Mumbai kal", reads it back | Says "हाँ, सही है" |
| Search | Spotlights the Search button | Taps it |
| Results | Summarises 3 trains in one sentence and suggests one | Says "हाँ" or "दूसरी दिखाओ" |
| Login | **Turns the mic off**, says "password आप ख़ुद टाइप कीजिए" | Types her own password |
| Passenger | Asks name, age, seat one at a time; reads each back | Speaks, or taps big answer chips |
| Review | Reads the whole booking back in her language | Confirms |
| Payment | **Stops.** "यहाँ से पैसे का काम है। मैं यहाँ रुक रही हूँ।" | Pays herself, or shows a family member first |

- 19 guided steps in **2 languages (Hindi and Marathi)**, with recovery lines for mumbles and wrong answers.
- Starts with `docker compose up` and **no API keys**: it falls back to pre-recorded audio and a rule-based parser.
- A one-tap scripted demo runs the full flow even without a microphone.

---

## 5 · Who it is for, and how many

**Primary users:** Indians in their 60s and 70s, in cities and small towns, who own an Android phone and speak an Indian language more comfortably than English. Many live apart from their children.

**Secondary users:** their adult children, who do these tasks for them today, remotely and with difficulty.

| Group | Size | Source |
|---|---|---|
| Indians aged 60+ (2022) | ~149 million | India Ageing Report 2023 (UNFPA) |
| …with smartphone access (42–45%) | **~60 million** | NSS Telecom Survey 2025 |
| Year-one target | **1,000 users** | Pune and Nagpur senior citizens' associations |

**Languages:** 10+ widely spoken Indian languages in the full product, so most of these ~60 million can use Saathi in their mother tongue. The prototype supports 2: Hindi and Marathi.

**The people whose day really changes** are the ones who still hand their phone to family for bookings and payments. No survey counts them yet, so our pilot measures it.

**The elderly share of India is growing**, projected to exceed 20% of the population by 2050 (UNFPA). This market gets bigger every year.

---

## 6 · Why Saathi is different

**Other tools either do nothing, or take over the phone. Saathi does neither.**

| Option today | What goes wrong | What Saathi does instead |
|---|---|---|
| Call a son or daughter | Blind instructions over a bad line; days of waiting | Sees the same screen the user sees, available any time |
| Ask an agent or neighbour | The phone, password and OTP leave the elder's hand | The phone never leaves her hand; Saathi refuses to hear secrets |
| Generic voice assistants | English-first, fast speech, answer questions but can't see your screen | A voice agent that knows the screen, guides the task step by step, Indian languages first |
| Computer-use agents that tap for you | Take over the phone, the same pattern scammers use | The user taps everything; the agent can't move money even if it tries |
| "Simple mode" launchers | Only change the home screen, not the apps people actually need | Guides inside the real apps, step by step |

**Our edge is trust, not cleverness.** Families will only allow a helper on a parent's phone if it provably cannot move money. Saathi is built around that one promise.

---

## 7 · Safety, enforced in code, not in a prompt

**Saathi never taps, types or submits anything. It never touches money or secrets.**

- **Hard stop on critical steps.** Every step that involves payment, OTP, password or final confirmation is labelled `critical`. After every AI call, a code guard forces the result to `stop` on those steps. No model output can override it.
- **The AI never crosses a safety line on its own.** Each task runs on a flow with its critical steps marked. In the prototype booking, the AI's only job is to turn speech into values like "from", "to" and "date".
- **The mic goes dead on secret fields.** On password, OTP and captcha steps, the browser drops audio before it leaves the phone, and the server separately refuses audio for those steps. Two independent checks.
- **Secrets are masked before anything is logged or sent.** A redaction step masks OTPs, Aadhaar and card numbers, including when they are **spoken as words** ("चार, पाँच, आठ, दो"). We found speech-to-text returns spoken numbers as words, so a digits-only filter would have missed them.
- **A test proves it.** An automated run uses an AI stub that always says "go ahead". The test asserts the flow still ends in `stop` at payment and never fills a sensitive field.
- **Saathi says its limits out loud** during setup, so families can trust it.

---

## 8 · Privacy the user can see

**Privacy is a screen in the app, not a footnote.**

- **No voice recordings are stored.** Our server has no code path that writes audio. A test fails the build if one appears.
- **Saathi only listens right after it asks something.** Outside that window, nothing leaves the phone. A mic pill shows the real mic state at all times.
- **Transcripts live in memory only**, for this session by default. A "delete my data" button clears them, and Saathi confirms out loud: "सब मिटा दिया".
- **Every company that hears your voice is named on screen**, with what it does with the audio. We don't claim more than the providers' own policies say.
- **We opt out of model training** on every provider account that offers it.

**What we will not claim:** that providers keep nothing, that data never leaves India, or legal compliance we haven't audited.

---

## 9 · What it depends on

**We own the pipeline. Every external service has a fallback, and the app still works with none of them.**

| Layer | Primary | Fallback 1 | Last resort (no key, no cost) |
|---|---|---|---|
| Speech-to-text | Sarvam `saaras:v4` or Deepgram Nova-3 (India endpoint, training opt-out) | Cartesia Ink (prototype: `ink-2` Hindi, `ink-preview` Marathi) | Browser speech recognition, plus big **tap chips** on every step |
| Understanding | Rule-based parser (passes 30 of 30 real transcripts in our test) | LLM for slot filling only, if a key is set | Rule parser alone. **No LLM is required** |
| Text-to-speech | Sarvam `bulbul:v4-flash` (slow pace 0.85) | Cartesia Sonic 3.6 | **Pre-recorded clips** of every Saathi line, committed in the repo |
| Flow and safety | Our own state machine and code guard | — | Same. Runs fully offline |
| Hosting | One Node container | — | `docker compose up` on any laptop |

**Why this shape:** Saathi's lines in a guided flow are known in advance, so we render them once. The only thing we truly need from a provider is hearing the user, and taps cover that too.

**Adding a language** means new lines, recorded clips and word lists, not new code. The same pipeline serves all 10+ languages.

---

## 10 · If a service gets costly or stops working

**No single company can switch Saathi off.**

| What happens | What Saathi does |
|---|---|
| A speech provider raises prices | Switch the order of the chain. Swapping providers is a config change, not a rewrite |
| A provider goes down mid-session | The next provider in the chain takes over; recorded clips keep Saathi speaking |
| All voice services are unavailable | Saathi still speaks from recorded clips, and the user answers by tapping big chips |
| LLM costs rise or the API stops | Nothing breaks. The rule parser already handles the flow without any LLM |
| A provider changes its privacy terms | Move to the India-hosted, no-training option; the privacy screen lists whoever is active |

**Cost today (estimated from public pricing):** about **₹5 for a 4-minute guided task** (such as a train booking) on Sarvam (₹0.49 per minute of speech-to-text, about ₹1.6 per minute of Saathi speech). The mic only streams after a question, which keeps cost and data low.

---

## 11 · Launch plan: first users

**We start where elders already gather and already trust someone.**

**Phase 1 · Pilot (months 0–2) · 30 elders, Pune and Nagpur**
- Recruit through **senior citizens' associations** (ज्येष्ठ नागरिक संघ) in both cities, through a demo at their regular meetings.
- 4 guided sessions each over 2 weeks: a train booking up to payment, and a WhatsApp voice note.
- Each elder first tries the booking alone, so we have a real baseline.

**Phase 2 · First 1,000 users (months 3–12) · Maharashtra**
- **Association champions:** one trained volunteer per association installs Saathi and runs a monthly "phone help" session.
- **Adult children as the channel:** a WhatsApp-shareable link and a one-page setup guide for sons and daughters to install it on a parent's phone, with the safety promise stated up front.
- **Add the next apps and tasks elders ask for:** UPI payments, electricity bill, gas cylinder booking, pension life certificate, WhatsApp.

---

## 12 · Launch plan: how we grow

**Growth comes from trust spreading person to person, then from partners who serve elders at scale.**

- **Word of mouth inside associations.** One satisfied elder at a meeting does more than any ad. Every association we enter becomes a referral hub for the next.
- **Family sharing.** "My mother booked her own ticket" is a story adult children share. Every install comes with a share link.
- **Partners who already reach elders:** pharmacies, pension and bank branches, senior centres and NGOs working on digital inclusion. They get a ready-made help tool; we get distribution.
- **From 2 languages to 10+.** Bengali, Telugu, Tamil, Gujarati, Kannada, Malayalam, Odia, Punjabi and more, each new state opening up with its own senior associations.
- **From one demo flow to any app.** The full product is an Android accessibility overlay that guides elders through WhatsApp, UPI, IRCTC and pension portals, using the same guide-don't-drive rules.

**Business model (to test in the pilot):** free for elders, always. Revenue from a family plan, and from institutions such as banks and service providers who want fewer elders stuck at their counters.

---

## 13 · How we will know it works

**Pilot targets (targets, not results yet):**

1. **At least 70%** of tasks completed without human help.
2. **30 days later, at least half** say they booked or messaged without asking family, checked by phone call and usage logs.
3. **Median task time under 15 minutes**, compared with days of waiting today.
4. **In the last session, at least half** finish the booking with Saathi switched off. Near zero can at baseline.
5. **Zero** OTP, PIN or password text in any log or model request.

**The real measure of impact:** the phone stays in the elder's hand, and no one else ever sees her OTP.

---

## 14 · Risks we have already planned for

| Risk | Our answer |
|---|---|
| Speech-to-text mishears elderly speech, especially one-word answers. We measured that a bare "हाँ" can come back empty | Saathi asks questions that invite longer answers, reads back every value, and shows tap chips the moment it doesn't understand |
| Voice "stop" isn't reliable in Marathi ("थांबा" came back as "Thumba" in our test) | A big visible stop button is the guarantee; voice stop is a convenience |
| Apps update and move their buttons | Find buttons by label, not position, and re-plan when the expected screen doesn't appear |
| Families refuse screen access because scammers abuse it | Never tap, never read OTPs or SMS, stop on payment, and say all of this aloud during setup |
| Google Play may reject accessibility use | Declare Saathi as an accessibility tool; ship the pilot as a direct install if review fails |

---

## 15 · Saathi

**Guides, never pays.**

- **Problem:** India's elders are stuck on apps built for the young, and the help they get today costs them days and puts their money at risk.
- **Solution:** a general voice AI agent that works across apps in 10+ Indian languages. It understands what the user wants, shows the next tap, lets them make it, and stops at money and secrets.
- **Prototype:** railway ticket booking in Hindi and Marathi, working end to end.
- **Users:** ~60 million smartphone owners in India aged 60+, starting with 1,000 in Pune and Nagpur.
- **Dependencies:** every service has a fallback, and the app runs with no keys at all.
- **Launch:** senior citizens' associations first, then families and partners who already serve elders.

**Repo:** https://github.com/Spartan-71/saathi · **Demo video:** `<youtube-url>` · **Team:** `<names>`

---

## Sources

- India Ageing Report 2023, UNFPA India and IIPS: 60+ population (~149 million, 2022) and projected share above 20% by 2050. https://india.unfpa.org/en/news/india-ageing-elderly-make-20-population-2050-unfpa-report
- NSS Comprehensive Modular Survey on Telecom 2025: smartphone access of 44.7% at ages 60–69 and 42% at 70+.
- Provider pricing, read 29 Nov 2026: Sarvam (https://docs.sarvam.ai/api/getting-started/pricing), Deepgram (https://deepgram.com/pricing), Cartesia (https://cartesia.ai/pricing).
- Measured by the team, 29 Nov 2026: speech-to-text results on Hindi and Marathi clips, one-word answer failures, spoken-number redaction, and the 30-of-30 rule-parser test. Details in `research/RECOMMENDATION.md`.
- The cost per booking is an estimate from public pricing and an assumed 1 minute of user speech plus 2 minutes of Saathi speech.
