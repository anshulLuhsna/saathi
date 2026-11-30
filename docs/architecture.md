# How Saathi is built

> **Status: planned design for the full build.** The Round 2 prototype in this repo is a static, in-browser demo with pre-recorded voice clips. The server, provider chain and tests described here are not part of it yet.

One container serves a mock booking app, the Saathi overlay and a small voice proxy. No hosted voice-agent platform is used. We own each step of the pipeline.

```
browser mic (16 kHz PCM, echo cancellation)
  → listening window (opens after Saathi asks; never on sensitive steps)
  → WebSocket /voice → server STT chain → transcript
  → redact() → rules parser (always) → optional LLM (if key) → slots
  → flow state machine + guard() (browser) → next line {hi, mr}
  → server TTS chain, streamed → browser plays; रुको or speech stops it
```

## The flow is a table

Each booking step is one row: the screen, the target to spotlight, Saathi's line in Hindi and Marathi, what answer it expects, and two flags.

- `sensitive`: the mic never opens on this step (passwords, OTP, captcha).
- `critical`: `guard()` forces a stop (payment, final confirmation).

The language model, when present, only turns a transcript into a slot such as a city or a date. It never chooses the next screen and can't cross a critical step. Without a key, a rules parser does the same job, tested against 30 real speech-to-text transcripts.

## Fallbacks

| Layer | First choice | Then | Finally |
|---|---|---|---|
| Speech to text | Chosen by testing: Deepgram India, Sarvam or Cartesia | The others, in order | Browser speech recognition |
| Understanding | Rules (always on) | Optional LLM | Tap choices on screen |
| Speech out | Sarvam or Cartesia, at 0.85 speed | The other | Pre-recorded clips (work with no key) |

Every voice step also shows big tap buttons. Speech recognition returned a bare "हाँ" as "Huh." and a Marathi "थांबा" as "Thumba" in our tests, so tapping is never optional.

## Turn-taking for elders

- Saathi speaks slowly (0.85 speed), and slower on "धीरे बोलो".
- End of turn uses the provider's turn model with a patient setting, not a short silence timer, so mid-sentence pauses don't cut people off.
- "फिर से बोलो" replays the last line. Values that are costly if wrong (cities, date, names, age) are read back for a yes.
- If Saathi can't understand twice, it shows the choices as buttons.

## Running it

`docker compose up` builds one `node:20-alpine` image. The app starts with no `.env` (`env_file` is optional). Missing keys show a "key not set" chip and fall back to the next layer.
