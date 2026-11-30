# Saathi · साथी

Saathi is a voice guide that helps elderly Indians use smartphone apps on their own, in their own language.

Saathi sits on top of an app and talks the user through each screen, one step at a time. It rings the spot to tap and waits. The user makes every tap and types every field. Saathi stops before passwords, OTPs, and payments, and says out loud why it stopped.

This repo holds the Round 2 prototype, a train-ticket booking flow in Hindi and Marathi. The full product is planned for any app and more than 10 Indian languages.

**Live demo:** https://saathi-wispr.vercel.app/

> The demo is an IRCTC-style booking flow. It is not affiliated with IRCTC. Nothing is booked or paid.

## Run it locally

The prototype is a static site. It needs no build step, no API keys, and no `.env` file, because all of Saathi's speech is pre-recorded and embedded in the page.

With Docker:

```bash
git clone https://github.com/anshulLuhsna/saathi.git
cd saathi
docker compose up
```

Open http://localhost:8080. If port 8080 is taken, run `PORT=9090 docker compose up` and open http://localhost:9090.

Without Docker, serve the `design/` folder with any static server:

```bash
python3 -m http.server 8080 -d design
```

Then open http://localhost:8080/prototype-live.html.

## Deploy to Vercel

[`vercel.json`](vercel.json) tells Vercel to serve `design/` and to send `/` to the live prototype. [`.vercelignore`](.vercelignore) keeps the build scripts and research files out of the upload.

1. Go to [vercel.com/new](https://vercel.com/new) and import this repo.
2. Keep the defaults. The framework preset is **Other**, and no environment variables are needed.
3. Click **Deploy**.

Vercel then redeploys on every push to `main` and gives every other branch its own preview URL. To deploy from the terminal instead, run `vercel --prod` in the repo root.

## Try the demo

The page shows a phone on the left and demo controls on the right. Browsers play sound only after the first tap on the page, so start with a tap.

1. On the phone, pick **हिंदी** or **मराठी**.
2. Saathi greets the user and asks where they want to go. Under **She could say**, pick an answer such as "पुणे से मुंबई कल की टिकट चाहिए". To pick the first answer, press **Space**.
3. Each time Saathi asks, tap the ringed target, as an elder would. Type in the fields yourself. Saathi never fills them.
4. Try the recovery paths: a mumbled answer, a spoken OTP, and the Android **◁** back button.
5. Watch the mic turn off on the login and captcha steps, and the hard stop at payment.

The demo controls also include these:

- **▶ Auto demo** plays the whole flow by itself.
- **Answer with my real voice** uses the browser's speech recognition instead of the answer list. It works in Chrome and Edge.
- **Jump to step** goes straight to any step.
- **↺ Restart** starts over.

## What the prototype covers

The flow has 22 guided steps. Each step has recorded voice lines in Hindi and Marathi.

| Stage | What Saathi does | What the user does |
|---|---|---|
| Trip | Hears "Pune to Mumbai, tomorrow" and reads it back | Confirms, then types From, To, and the date |
| Search | Rings the Search button | Taps it |
| Results | Sums up the trains in one sentence and suggests one | Picks a train and a class |
| Login | Turns the mic off and asks the user to type their own password | Types the password |
| Passenger | Rings each field, says what goes in it, and reads it back | Types name and age, picks gender, seat, and insurance |
| Review | Reads the whole booking back | Confirms |
| Captcha | Keeps the mic off | Types the captcha |
| Payment | Stops, explains that money is involved, and offers to send the details to a family member on WhatsApp | Pays, or asks family first |

Recovery lines cover silence, mumbles, wrong taps, a spoken secret ("don't say your OTP out loud"), and requests to repeat or slow down.

## Safety rules

Every screen and voice line follows these rules. The full set is in [Claude.md](Claude.md).

- **Saathi guides and never drives.** It never taps, types, selects, or submits anything.
- **Money and secrets get a hard stop.** Payment, OTP, password, and final-confirmation steps always stop and hand control back to the user.
- **The mic stays off on sensitive steps.** Saathi doesn't listen on password, OTP, and captcha screens.
- **Saathi says its limits out loud.** For example, "I will never ask for your PIN or OTP." Families learn to trust it, and elders learn to spot scams.
- **Every screen is built for elders.** Large type, high contrast, a slow speaking pace of 0.85×, one instruction at a time, and a big tap button for every voice question.

## How it's built

The prototype is one HTML page, [`design/prototype-live.html`](design/prototype-live.html), with no framework. The page embeds the voice clips as base64, along with the measured speech timing of each clip, so captions and highlights follow the real audio. The flow is a table of steps. Each step names a target to ring, its clips in each language, the answer it expects, and a `sensitive` flag that keeps the mic off.

All clips play through one Web Audio context that opens on the first tap and stays running. The output device is already awake when a clip starts, so it doesn't cut off the first word.

Cartesia Sonic rendered the clips at 0.85× speed, with the voice Sneha for Hindi and Tanvi for Marathi. To re-render them, copy `.env.example` to `.env`, add your `CARTESIA_API_KEY`, and run:

```bash
python3 design/tools/render_extra_clips.py
python3 design/tools/clip_timing.py --inject design/prototype-live.html
```

The first script renders missing recovery and extra lines into `design/audio/`. The second script measures every clip and embeds the clips and their timing in the page.

The full build is planned, not built. It adds a server-side voice pipeline: speech-to-text with fallbacks across Sarvam, Deepgram, and Cartesia, a rules parser with an optional LLM to read values out of speech, a code-enforced guard on critical steps, and redaction of spoken numbers. [docs/architecture.md](docs/architecture.md) and [docs/privacy.md](docs/privacy.md) describe it. [research/RECOMMENDATION.md](research/RECOMMENDATION.md) has the research and sources behind these choices.

## Repository layout

```
saathi/
├── Overview.md               # problem, users, impact (start here)
├── Claude.md                 # build protocols for elders: safety, voice, visual rules
├── Onboarding.md             # first-run "getting to know you" flow
├── vercel.json               # Vercel: serve design/, / → prototype-live.html
├── docker-compose.yml        # nginx serving design/ on port 8080
├── deploy/nginx.conf         # nginx: / → prototype-live.html
├── .env.example              # optional key for the clip-rendering scripts
├── design/                   # everything the site serves
│   ├── prototype-live.html   # the live prototype (main page)
│   ├── prototype.html        # earlier click-through
│   ├── mockups.html          # three UI directions
│   ├── mockups-v2.html       # chosen card design
│   ├── onboarding-mockups.html
│   ├── audio/                # voice clips (hi/, mr/, 41 each) and a listening page
│   ├── golden-utterances.json  # real speech-to-text transcripts used for matching
│   ├── SCRIPT.md             # every line Saathi speaks, accepted answers, recovery lines
│   ├── VIDEO_SCRIPT.md       # demo video script
│   ├── tools/                # clip rendering and timing scripts (not deployed)
│   └── video-screens/        # 35 film-order screens, animatic, renderer
├── docs/
│   ├── architecture.md       # planned full-build architecture
│   └── privacy.md            # planned privacy model
├── pitch/
│   └── PITCH_DECK.md         # Round 2 pitch deck (Marp source)
└── research/
    ├── RECOMMENDATION.md     # voice stack, guardrails, and build decisions, with sources
    ├── PITCH.md              # demo storyboard and deck outline
    ├── deck/                 # deck draft (HTML and PDF) with screenshots
    ├── probes/               # speech-to-text matching probe and prototype checks
    └── audio-samples/        # test clips used to compare speech-to-text providers
```

The site also serves these pages at the same address: `/prototype.html`, `/mockups.html`, `/mockups-v2.html`, `/onboarding-mockups.html`, and `/audio/`.

## Pitch

- The deck source is [pitch/PITCH_DECK.md](pitch/PITCH_DECK.md). To export it as a PDF, run `npx @marp-team/marp-cli@4.0.3 pitch/PITCH_DECK.md --pdf --allow-local-files`.
- The deck draft is [research/deck/saathi-deck-draft.pdf](research/deck/saathi-deck-draft.pdf).
