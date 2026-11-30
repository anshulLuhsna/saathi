# Saathi · साथी

**A voice AI agent that helps elderly Indians use smartphone apps on their own, in their own language.**

Saathi sits on top of any app and talks the user through each screen, one step at a time. It rings the spot to tap and waits for them. **The user makes every tap and types every field.** Saathi stops before passwords, OTPs and payments, and explains why out loud.

The Round 2 prototype is a train-ticket booking flow in **Hindi and Marathi**. The full product is planned for any app and 10+ Indian languages.

> Demo of an IRCTC-style booking flow. It is not affiliated with IRCTC. Nothing is really booked or paid.

---

## Quick start

```bash
git clone https://github.com/Spartan-71/saathi.git
cd saathi
docker compose up
```

Open **http://localhost:8080**.

- **No API keys and no `.env` file are needed.** All of Saathi's speech is pre-recorded and built into the page.
- Port 8080 already in use? Run `PORT=9090 docker compose up` and open http://localhost:9090.
- **Without Docker:** run `python3 -m http.server 8080 -d design`, then open http://localhost:8080/prototype-live.html.

## Deploy to Vercel

The app is a static site, so there is no build step. [`vercel.json`](vercel.json) serves `design/` and sends `/` to the live prototype.

1. Import this repo at [vercel.com/new](https://vercel.com/new) and keep the defaults (Framework Preset: **Other**).
2. Press **Deploy**. No environment variables are needed.

From the command line, run `vercel --prod` in the repo root instead.

## Try the demo

The page shows a phone on the left and demo controls on the right.

1. On the phone, pick **हिंदी** or **मराठी**.
2. Saathi greets the user and asks where they want to go. In **"She could say"**, pick an answer such as *"पुणे से मुंबई कल की टिकट चाहिए"*. You can also press **Space** to pick the first answer.
3. Tap the **ringed target** each time Saathi asks, just as an elder would. Type in the fields yourself, because Saathi never fills them.
4. Try the recovery paths too: a mumbled answer, a spoken OTP, or the Android **◁ back** button.
5. Watch the **mic turn off** on the login and captcha steps, and the **hard stop** at payment.

Other controls:

- **▶ Auto demo** plays the whole flow by itself.
- **Answer with my real voice** uses Chrome's speech recognition instead of the answer list.
- **Jump to step** goes straight to any step. **↺ Restart** starts over.

## What the prototype covers

There are 22 guided steps, each with recorded voice lines in both languages:

| Stage | What Saathi does | What the user does |
|---|---|---|
| Trip | Hears "Pune to Mumbai, tomorrow" and reads it back | Confirms, then types From, To and the date |
| Search | Rings the Search button | Taps it |
| Results | Sums up the trains in one sentence and suggests one | Picks a train and a class |
| Login | **Turns the mic off.** Asks the user to type their own password. | Types the password |
| Passenger | Rings each field, says what goes in it, and reads it back | Types name and age, picks gender, seat and insurance |
| Review | Reads the whole booking back | Confirms |
| Captcha | **Mic stays off** | Types the captcha |
| Payment | **Stops.** Explains that money is involved and offers to send the details to a family member on WhatsApp. | Pays, or asks family first |

Recovery lines cover silence, mumbles, wrong taps, a spoken secret ("don't say your OTP out loud"), and requests to repeat or slow down.

## Safety principles

These are the rules every screen and voice line follows. The full set is in [docs/design-rules.md](docs/design-rules.md).

- **Guides, never drives.** Saathi never taps, types, selects or submits anything.
- **Hard stop on money and secrets.** Payment, OTP, password and final-confirmation steps always stop and hand control back.
- **Mic off on sensitive steps.** On password, OTP and captcha screens, Saathi doesn't listen.
- **Says its limits out loud.** For example: *"I will never ask for your PIN or OTP."* This helps families trust it and helps elders spot scams.
- **Built for elders.** Large type, high contrast, a slow speaking pace (0.85×), one instruction at a time, and a big tap button for every voice question.

## Repository layout

```
saathi/
├── docker-compose.yml        # nginx serving design/ on port 8080
├── deploy/nginx.conf         # "/" → prototype-live.html
├── .env.example              # optional key, used only by the clip-rendering scripts
├── design/                   # everything the app serves
│   ├── prototype-live.html   # ★ the live prototype (main screen)
│   ├── prototype.html        # earlier click-through
│   ├── mockups.html          # three UI directions
│   ├── mockups-v2.html       # chosen card design
│   ├── onboarding-mockups.html
│   ├── audio/                # Saathi's voice clips (hi/, mr/) and a listen page
│   ├── golden-utterances.json# real speech-to-text transcripts used for matching
│   ├── SCRIPT.md             # every line Saathi speaks, accepted answers, recovery lines
│   ├── VIDEO_SCRIPT.md       # demo video script
│   ├── tools/                # clip timing and rendering scripts
│   └── video-screens/        # 35 film-order screens, animatic, renderer
├── docs/
│   ├── overview.md           # problem, users, impact (start here)
│   ├── design-rules.md       # build protocols for elders: safety, voice, visual rules
│   ├── onboarding.md         # first-run "getting to know you" flow
│   ├── architecture.md       # planned full-build architecture
│   └── privacy.md            # planned privacy model
├── pitch/
│   └── PITCH_DECK.md         # Round 2 pitch deck (Marp source)
└── research/
    ├── RECOMMENDATION.md     # voice stack, guardrails and build decisions, with sources
    ├── PITCH.md              # demo storyboard and deck outline
    ├── deck/                 # deck draft (HTML and PDF) with screenshots
    ├── probes/               # speech-to-text matching probe and prototype checks
    └── audio-samples/        # test clips used to compare speech-to-text providers
```

With the app running, the other pages are served at the same address: `/prototype.html`, `/mockups.html`, `/mockups-v2.html`, `/onboarding-mockups.html` and `/audio/`.

## How it's built

**Prototype (this repo).** A single self-contained HTML page with no framework and no build step. The voice clips are embedded in the page as base64, along with their measured speech timing, so captions and highlights follow the real audio. The flow is a table of steps. Each step has a target to ring, clips in Hindi and Marathi, the answer it expects, and a `sensitive` flag that keeps the mic off. Real-voice mode uses the browser's Web Speech API.

**Voice.** The clips were rendered with Cartesia Sonic (voices Sneha for Hindi and Tanvi for Marathi) at 0.85× speed. To re-render them, copy `.env.example` to `.env`, add a `CARTESIA_API_KEY`, and run:

```bash
python3 design/tools/render_extra_clips.py                                # render missing recovery and extra lines
python3 design/tools/clip_timing.py --inject design/prototype-live.html   # embed clips and timing in the page
```

**Full build (planned).** A server-side voice pipeline: speech-to-text with fallbacks across Sarvam, Deepgram and Cartesia, a rules parser with an optional LLM to read values out of speech, a code-enforced guard on critical steps, and redaction of spoken numbers. See [docs/architecture.md](docs/architecture.md) and [docs/privacy.md](docs/privacy.md). The research behind these choices is in [research/RECOMMENDATION.md](research/RECOMMENDATION.md).

## Pitch

- Deck source: [pitch/PITCH_DECK.md](pitch/PITCH_DECK.md). Export it with `npx @marp-team/marp-cli@4.0.3 pitch/PITCH_DECK.md --pdf --allow-local-files`.
- Deck draft (PDF): [research/deck/saathi-deck-draft.pdf](research/deck/saathi-deck-draft.pdf)
