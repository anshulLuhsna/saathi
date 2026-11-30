# Demo video and pitch deck plan

Both are required for submission: a YouTube video of 3 minutes or less and a PDF deck. This file plans them so recording on Monday afternoon is execution, not invention.

## Demo video storyboard (target 2:50)

Record the phone frame on a laptop screen with an external mic. Saathi's voice comes from the laptop speakers, so keep it in the recording. Burn in English subtitles for everything spoken, because judges may not read Devanagari.

| Time | Shot | What's said or shown | Why it's in |
|---|---|---|---|
| 0:00 to 0:15 | Title card, then a real elder's hands holding a phone (or a stand-in) | VO: "Booking a train ticket is a 12-screen maze. For 60-year-olds in Pune, it often means waiting for a son to come home." | The problem, in one human line |
| 0:15 to 0:25 | App home, language pick | Taps "मराठी" or "हिंदी". Saathi greets. | Shows it starts with no setup |
| 0:25 to 0:50 | Listening state | The user says "पुणे से मुंबई कल की टिकट चाहिए". The caption fills in live. Saathi reads back "पुणे से मुंबई, कल 30 नवंबर। सही है?" and the user says "हाँ, सही है". | Voice in, confirmation out |
| 0:50 to 1:10 | Guided step with spotlight | Saathi tells the user to tap the orange "Search Trains" button. The user taps it. Saathi summarises three trains in one sentence and recommends one. | Guidance, not autopilot: the user taps |
| 1:10 to 1:25 | Password step | Saathi says the mic is off and the user should type the password. The mic pill turns grey. Overlay text: "Mic hard-muted. No audio leaves the phone." | Privacy you can see |
| 1:25 to 1:50 | Passenger form | Name, age said as a word ("सड़सठ"), "खिड़की". One deliberate mumble triggers "didn't catch that", and the tap chips appear. The user taps 67. | Robustness for real elders |
| 1:50 to 2:05 | "phir se bolo" and "dheere bolo" | The user asks Saathi to repeat. It replays more slowly. | Turn-taking built for elders |
| 2:05 to 2:30 | Stop before payment | The full stop screen. Saathi explains it won't pay and offers "बेटे को दिखाएँ". | The core safety promise |
| 2:30 to 2:45 | Privacy screen, then a terminal | Toggles, the provider list, "delete my data". Cut to `docker compose up` with no `.env` and the app loading. | Privacy as a feature, and it runs keyless |
| 2:45 to 2:50 | End card | "Saathi. Guides, never pays." Repo URL. | Memorable close |

**Recording rules.**
- Record 3 takes of each voice segment. Use the scripted demo as a safety take for every shot.
- Show at least one real mistake and its recovery. A flawless run looks staged.
- Don't show the real IRCTC site, logo, or the word IRCTC on screen beyond the footer disclaimer.

## Pitch deck outline (8 slides, export to PDF)

1. **Saathi.** "A voice companion that helps India's elders book on their phones, and stops before money moves." One screenshot of the guided-step screen.
2. **The problem.** Elders who speak Hindi or Marathi, low digital confidence, apps built for the young. Use one sourced statistic or a short quote from a real elder you talked to. No unsourced numbers.
3. **What Saathi does.** Three pictures: it listens in your language, shows where to tap, and stops at money and secrets.
4. **Demo flow.** A 6-step strip from "Pune se Mumbai kal" to the payment stop.
5. **How it works.** Browser mic, VAD gate, our STT chain, rule and LLM slots, state machine with a code guard, TTS chain. Label each box with its provider and the fallback beneath it. Use the phrase "we own the pipeline".
6. **Safety by design.** Saathi never clicks Pay or Confirm. The mic is muted on password and OTP steps. Card, Aadhaar and OTP numbers are redacted. A test proves the flow can't cross a critical step.
7. **Privacy you can see.** The privacy screen, plus only the claims section 7 of RECOMMENDATION.md allows. If Deepgram-India with `mip_opt_out` passes block 0, lead with "your voice is processed in India and not kept or trained on".
8. **What's next and the ask.** More flows (electricity bill, pension certificate, gas booking), WhatsApp-native delivery, a trusted-family mode. Close with the team and repo link.

**Deck rules.**
- Every number has a source in the speaker notes.
- No IRCTC logo. Say "IRCTC-style booking flow (demo)".
- Measured facts from this research can be used as-is: the IRCTC bot block, the one-word STT failure we designed around, and keyless startup.

## Slide 2 sources (verified 29 Nov 2026)

- **20%+ by 2050.** The elderly share is "projected to double to over 20% of total population by 2050". Source: UNFPA India Ageing Report 2023, https://india.unfpa.org/en/news/india-ageing-elderly-make-20-population-2050-unfpa-report
- **2 in 5 aged 60+ can use the internet.** Smartphone access is 44.7% at ages 60 to 69 and 42% at 70+. Source: NSS Comprehensive Modular Survey on Telecom 2025, cited in ThePrint (25 Sep 2026), https://theprint.in/opinion/from-aadhaar-to-upi-how-indias-digital-rails-can-include-not-exclude-older-adults/3053392/
- **51% avoid digital modes for fear of errors.** The same survey found 66% find digital tools "too confusing". Source: HelpAge India, released 13 Jun 2025, 10 cities, 5,798 participants (30% aged 60+), https://www.outlookmoney.com/news/digital-divide-among-elderly-66-find-digital-tools-too-confusing
- Caveat: the UNFPA page gives the share, not the headcount. Don't quote "149 million" or "347 million" without opening the report PDF itself.

## Timing budget (computed 29 Nov from clip lengths and prototype pauses)

The full scripted flow runs about **1:55 in Hindi** and **1:58 in Marathi**. That figure is Saathi's audio plus the prototype's fixed pauses. Live mode adds the user's own replies and recognition time, a guessed 20 to 40 s more. That's too long for a 3:00 video with an intro and a privacy section, so jump-cut the routine passenger steps.

| Keep on screen | Seconds (Hindi) | Why |
|---|---|---|
| welcome + user says the trip | 7.6 + ~3 | Voice in |
| trip read-back + "हाँ, सही है" | 6.1 + ~2 | Confirmation |
| tap Search (spotlight) | 4.9 | Guidance |
| results count + pick | 2.2 + 9.8 | Saathi recommends |
| tap the class chip | 4.6 | Guidance |
| login, mic off | 9.1 | Privacy you can see |
| age, misheard, then chips | 8.8 | Recovery for real elders |
| review read-back | 15.2 | Confirmation before money |
| payment stop | 11.9 | Core promise |
| **Flow subtotal** | **about 85 + about 5 of user speech, so about 1:30** | |

Cut with a jump cut and a caption ("name, gender, seat, insurance filled the same way"): name, name read-back, gender, seat, the seat-not-guaranteed note, insurance, the confirmed-berths-only question and continue. Those total about 40 s. The prototype now has 19 steps.

| Video section | Budget |
|---|---|
| Problem intro + slide-2 stats | 0:15 |
| Flow (above) | 1:30 |
| "फिर से" / "धीरे बोलो" demo | 0:10 |
| Privacy screen + delete | 0:15 |
| `docker compose up`, no keys | 0:10 |
| End card | 0:05 |
| **Total** | **2:25**, which leaves 35 s of slack for live recognition time |

## Gaps against build_requirements.md (found at the end of 29 Nov)

The official brief says judges "read the words in your deck, not the pictures", and the deck must cover four things. The draft deck is missing:

1. **Who it's for and how many.** Needs a sourced count of India's 60+ population and of Hindi and Marathi speakers. The MoSPI "Elderly in India 2021" PDF (over 10 MB) and the UNFPA report and Census C-16 PDFs couldn't be read as text this session. Open them by hand.
2. **What it depends on, and what happens if a service gets costly or stops.** The answer exists in RECOMMENDATION.md: the fallback chain, pre-recorded clips, the rules parser with no LLM, and the browser speech fallback. It needs its own slide.
3. **Launch plan.** First users and growth. Not written yet.
4. **Slide 3 is picture-led.** Add a text line under each screenshot.

Also: the video may be **public or unlisted**, not only public. Only one submission is allowed. A live link is optional and earns a small bonus.
