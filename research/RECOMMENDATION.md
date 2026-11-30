# Saathi: research and recommendation

Researched 29 Nov 2026. No app code yet. Deadline is 30 Nov 2026, 23:59 IST.

**Goal.** Ship one demo that works end to end. An elderly person says "Pune se Mumbai kal ki ticket chahiye". Saathi then guides them by voice, in Hindi or Marathi, through search, train choice, passenger details and review. It stops at payment. Judges must be able to run it with `docker compose up` and no keys.

**Companion files:**

- [../design/mockups.html](../design/mockups.html) has three UI directions, each with six screens, in Hindi and Marathi.
- [../design/SCRIPT.md](../design/SCRIPT.md) has every line Saathi speaks, the accepted answers per step, and the recovery lines.
- [../design/audio/index.html](../design/audio/index.html) has the rendered happy path in both languages (Cartesia, 48 clips, including split lines and recovery lines).
- [../design/prototype.html](../design/prototype.html) is a click-through of direction B with C's spotlight, playing those clips. Serve the `design/` folder over http, or open the file directly in Chrome. An automated run with stubbed audio reached the payment stop in both languages, covering all 17 steps and the age mishear recovery.
- [PITCH.md](PITCH.md) has the 3-minute demo storyboard and the 8-slide deck outline.
- [audio-samples/](audio-samples/) has the STT probe clips.
- [../design/golden-utterances.json](../design/golden-utterances.json) has 20 real STT transcripts, and [probes/match_probe.py](probes/match_probe.py) is the rule matcher that passes all 20.
- [deck/deck.html](deck/deck.html) and [deck/saathi-deck-draft.pdf](deck/saathi-deck-draft.pdf) are the 8-slide pitch deck draft.
- [../README.md](../README.md) is the judge-facing README.
- [../docs/privacy.md](../docs/privacy.md) and [../docs/architecture.md](../docs/architecture.md) are the two docs the README links to.

Every claim carries a link, or a label: **measured** (we ran it this session), **inferred**, or **guess**.

---

## 1. One-page recommendation

**Architecture.** Build option (a). That means a mock IRCTC-style booking web app inside a phone frame, with Saathi as an overlay on top. It is the only option that judges can run reliably on any laptop. It also avoids IRCTC's bot defences and terms. One Node container serves the web app and a small voice proxy.

**Voice stack.** Use Sarvam for TTS in both languages, with Cartesia TTS and pre-recorded clips as fallbacks. For STT, block 0 picks between two options. Sarvam is the accuracy pick on paper. Deepgram on its India endpoint with `mip_opt_out=true` is the privacy pick, because the voice stays in India and isn't kept (section 7). Cartesia is the third contender. It's the only one we've measured, and the only one with documented model-based turn detection (a "Patient" preset, section 5). But it runs in the US and trains on data unless you opt out. Pick on block-0 results in this order: accuracy on the golden clips, then privacy, then turn handling. The browser is the last fallback.

- Sarvam is the only provider with Hindi and Marathi on both STT and TTS. Its STT `saaras:v4` lists `hi-IN` and `mr-IN` and has a `codemix` mode for Hinglish ([saaras model page](https://docs.sarvam.ai/api/api-guides-tutorials/models/saaras)). Its TTS `bulbul:v4-flash` lists `hi-IN` and `mr-IN` ([bulbul model page](https://docs.sarvam.ai/api/api-guides-tutorials/models/bulbul)).
- Slow speech is a core need for elders. Sarvam documents `pace` from 0.5 to 2.0 ([TTS WebSocket docs](https://docs.sarvam.ai/api/api-guides-tutorials/text-to-speech/streaming-api/web-socket.md)). Cartesia takes `speed` from 0.6 to 1.5, used in our probe. Deepgram has no Hindi or Marathi voice at all.
- Cartesia is the only provider we've actually run. Hindi and Marathi STT worked on full sentences, including slow 8 kHz speech. Bare one-word answers failed (section 4). Sarvam stays first because it covers both languages in both directions on paper. Block 0 can swap the order.
- I'm pushing back on the "Deepgram STT plus Cartesia TTS for Hindi" split you suggested. Two stacks for two languages doubles the code paths for no gain we can show. Keep Deepgram and Cartesia as the fallback chain, so the "we own the pipeline" story stays true.

**Planner.** Use a predefined state machine for the booking flow, with each step carrying a safety label. The LLM only turns speech into slots (`{from, to, date, class, ...}`). It never decides what screen comes next or whether to cross a critical step. Without keys, a rule-based parser plus a scripted demo replaces the LLM.

**Guardrails.** Use rule-based stops, enforced in code. Every step that touches payment, OTP, password or a final confirmation carries `critical`. Code overrides any planner output on a critical step to `stop`. No LLM call can change that. Details are in section 6.

**Privacy.** Privacy is a visible screen, not a footnote. Audio is never written to disk. Transcripts live in memory only, and a "delete my data" button clears them. The mic hard-mutes on any password or OTP field. The screen names every provider that hears your voice. Section 7 lists what we can and can't honestly claim. Our providers are different. Both train on submitted data by default, and Sarvam keeps it 30 days by default. So we opt out on both accounts and say so plainly on the screen (section 7).

**Why this shape.** Each principle below changed a concrete choice.

- **Exhaust the design space.** I compared four architectures and built three competing UI directions instead of one.
- **Experience first.** Slow TTS pace, big tap fallbacks on every voice step, and confirming what was heard all made it into the design. Live IRCTC fidelity lost to demo reliability.
- **Laziness protocol.** One provider covers both languages. One container. No bundler, no Pipecat, no Python.
- **Subtract before you add.** The APK, the hybrid browser and the Android emulator were cut before planning anything on top of them.
- **Prove it works.** These claims rest on runs in this session:
  - IRCTC rejecting an automated search.
  - The missing Marathi browser voice.
  - Cartesia handling Marathi on `ink-preview`.
  - One-word answers failing.
  - The rule matcher passing 20 of 20 real transcripts.
  - The optional `.env` working under Compose.
  - A 10 s cold build.
  - Chrome 158's speech availability.
  - The prototype reaching the payment stop in both languages.
  - The accessibility measurements.

  Provider latency is still unmeasured, so the build plan opens with a probe script.

---

## 2. Architecture options

| | (a) Mock app + overlay | (b) Real browser on IRCTC | (c) Hybrid real + mock | (d) Android accessibility overlay |
|---|---|---|---|---|
| Build in ~1.5 days | Yes. All screens are ours. | No. Login, captcha and OTP block every run. | No. Two systems to build. | No. New app, a11y service and emulator. |
| `docker compose up`, no keys | Yes. One Node image. | Needs IRCTC credentials. We must never type the user's password. | Partly. | Needs KVM. See verdict below. |
| Demo reliability | High. Data is deterministic. | Low. Measured: IRCTC sent our in-app browser to an error page on the first search (29 Nov). | Medium. | Low on judges' machines. |
| Legal / ToS risk | Low if we use no logo and add a "demo, not IRCTC" label. | High. IRCTC has captcha on registration, login and booking to stop automation ([PIB](https://pib.gov.in/PressReleasePage.aspx?PRID=1705483)) and deactivated crores of IDs in anti-bot sweeps ([Business Standard](https://www.business-standard.com/india-news/irctc-deploys-ai-solution-to-curb-illegal-booking-blocks-3-5-cr-fake-ids-125060401414_1.html)). | High for the real part. | Low. |
| Convincing on video | High if the mock matches the real look. | Highest, if it ran. | High. | High. |
| Verdict | **Pick this.** | Reject. | Reject. | Reject for judges. |

**Android-in-Docker verdict: no.**

- budtmo/docker-android runs on Ubuntu only. Mac and Windows users need a Linux VM with nested virtualization ([README](https://github.com/budtmo/docker-android)).
- Android's docs say you can't run a VM-accelerated emulator inside another VM, naming Docker among the examples ([emulator acceleration](https://developer.android.com/studio/run/emulator-acceleration)). Docker Desktop on Mac runs containers in a Linux VM, so judges on Macs would get no acceleration (inferred).
- Images are large. HQarroum's API 33 image is 5.84 GB uncompressed and needs 4 GB RAM ([HQarroum/docker-android](https://github.com/HQarroum/docker-android)). It supports only x86 and x86_64, so it won't run on Apple Silicon.
- budtmo does show the screen in a browser over noVNC on port 6080 ([README](https://github.com/budtmo/docker-android)). That part would work.
- Pre-granting the accessibility service: the Android docs I read don't document doing it over adb ([a11y service guide](https://developer.android.com/guide/topics/ui/accessibility/service), [adb](https://developer.android.com/tools/adb)). The usual `settings put secure enabled_accessibility_services` trick is unverified.
- An APK plus a web demo doubles the build for a surface judges won't open. Cut it.

---

## 3. Realism: how IRCTC looks today

**Observed live on 29 Nov 2026** (in-app browser, mobile viewport, `irctc.co.in/nget/train-search`):

- A first-visit popup asks for a language: "हिंदी / English". It carries a Tatkal Aadhaar banner ("From July 1, 2025 Only Aadhaar Verified users can book Tatkal").
- The header is a dark navy bar with a hamburger menu, the "IRCTC" wordmark, a bell and a profile icon.
- The search form has these fields, top to bottom: From (with a swap button), To, a date as `DD/MM/YYYY`, Class ("All Classes"), Quota ("GENERAL"), Concession Type ("None"), a "Flexible With Date" checkbox, and a full-width orange **Search Trains** button.
- Station autocomplete shows `PUNE JN. - PUNE (PUNE)` with "MAHARASHTRA" beneath it. `CSMT` resolves to `C SHIVAJI MAH T - CSMT (MUMBAI)`.
- Quota options: GENERAL, LADIES, LOWER BERTH/SR.CITIZEN, PERSON WITH DISABILITY, DUTY PASS, TATKAL, PREMIUM TATKAL.
- Class options include Anubhuti (EA), AC First Class (1A), Vistadome AC (EV), Exec. Chair Car (EC), AC 2 Tier (2A), First Class (FC), AC 3 Tier and more.
- Clicking Search sent us to `/nget/error`: "Sorry!!! Please Try again!!", listing new tab, back button, double click or idle as causes. We stopped there and didn't retry.

**From secondary guides, not verified live:**

- Login needs a username, password and captcha, with Aadhaar OTP for some windows ([MakeMyTrip guide](https://www.makemytrip.com/railways/irctc-info/irctc-next-generation-eticketing-system.html), [Scroll](https://scroll.in/announcements/933210/how-to-book-e-tickets-on-irctc-step-by-step-easy-guide)).
- "Book Now" on a train opens the passenger details page. Mobile and email are entered for ticket delivery (same sources).
- The senior citizen fare concession was suspended in March 2020, and secondary sources say it hadn't been restored as of 2026 ([EaseMyTrip](https://www.easemytrip.com/blog/senior-citizen-train-concessions-india), [CitizenNest](https://www.citizennest.com/guide/railway-concession-senior-citizen)). The LOWER BERTH/SR.CITIZEN quota still exists (observed above).

**From IRCTC's own page:** the mobile apps validate berth choices per cabin, at most 2 lower, 2 middle, 2 upper, 1 side lower and 1 side upper. E-ticket passengers get optional travel insurance, and the premium was revised to ₹0.45 from 17 Feb 2024 ([irctc.com internet ticketing](https://www.irctc.com/internet-ticketing.php)). The mock's passenger form should carry a berth-preference dropdown and an insurance yes/no.

**From copies of IRCTC's app user guides and travel guides** (secondary sources; the official PDF wasn't reachable):

- **Screen order after the train list:** Passenger Details, Reservation Choice, GSTIN Details, Review Journey, then Payment Options ([Android guide copy](https://www.scribd.com/document/523334400/UserGuideIRCTC), [iOS guide copy](https://www.scribd.com/document/807449941/UserGuideIRCTCiOS)).
- **Add Passenger fields:** name, age, gender, berth preference, nationality and food choice. Elsewhere on the screen is a coach preference and a "book only if confirmed berths are allotted" option (same guides). The name field takes about 15 to 16 characters, and the berth preference isn't guaranteed ([FabHotels](https://fabhotels.com/blog/indian-railways/irctc)).
- **Before payment:** a "Consider for Auto Upgradation" checkbox ([Railrecipe](https://www.railrecipe.com/blog/irctc-auto-upgradation-of-railway-tickets/)).
- **Still from memory and unverified:** the train list's per-class availability chips (`AVAILABLE-0045`, `RAC 12`, `WL 23`) and a second captcha on Review Journey.

**Implications for the mock and Saathi:**

- Add a Reservation Choice block with two checkboxes, "book only if confirmed berths" and "consider for auto upgradation". Saathi should explain them in one line each and leave the user to decide. Don't default them silently.
- Saathi should tell the user that berth preference is a request, not a promise. That matters for elders who need a lower berth: "नीचे की सीट की कोशिश करेंगे, पक्का नहीं है।"
- The name field's limit of about 15 characters means a long spoken name needs a read-back of the truncated value.

**How to look real without copying protected assets.**

- Use no IRCTC or Indian Railways logo. Name the mock "Rail Ticket (demo)" with a plain train glyph.
- Reuse the *layout and flow*: field order, quota names, class codes, card structure, and the navy header with an orange primary button. Colours and field labels are functional, not logos (inferred, not legal advice).
- Use real public train numbers and names for Pune to CSMT (for example 12124 Deccan Queen), with sample times and fares labelled "sample data".
- Put a persistent footer on every screen: "Demo. Not affiliated with IRCTC. No real booking."

---

## 4. Voice pipeline

### Provider facts (from current docs)

| | Hindi STT | Marathi STT | Hindi TTS | Marathi TTS | Streaming | Speed control | Price |
|---|---|---|---|---|---|---|---|
| **Sarvam** | `saaras:v4` yes | yes | `bulbul:v4-flash` yes | yes | STT WS with VAD events; TTS WS | TTS `pace` 0.5 to 2.0 | STT ₹0.49/min; TTS v4-flash ₹2 per 1k chars; ₹100 free on signup ([pricing](https://docs.sarvam.ai/api/getting-started/pricing)) |
| **Deepgram** | Nova-3 `hi` yes | Nova-3 `mr` yes ([models](https://developers.deepgram.com/docs/models-overview)) | Aura-2: no | no ([TTS models](https://developers.deepgram.com/docs/tts-models)) | Nova-3 streaming | n/a | Nova-3 streaming $0.0048/min mono, $0.0058/min multi, promo ([pricing](https://deepgram.com/pricing)) |
| **Cartesia** | Ink-2: `hi` yes (measured) | Ink-2: no. **`ink-preview`: yes (measured)** | Sonic 3.6 `hi` yes | Sonic 3.6 `mr` yes ([Sonic](https://docs.cartesia.ai/build-with-cartesia/tts-models/latest.md)); 4 native `mr` voices | STT and TTS WebSocket endpoints ([pricing doc](https://docs.cartesia.ai/pricing.md)) | TTS `speed` 0.6 to 1.5 (connector schema, used in probe) | TTS ~1 credit/char; Ink-2 3 credits/sec (~$0.40/hr on Scale) ([pricing](https://cartesia.ai/pricing)) |
| **Browser Web Speech** | Chrome 158: server **available**; on-device **downloadable** (measured) | Chrome 158: server **available**; on-device unknown (timed out) | OS voices | **Measured: no Marathi voice** on this Mac. Only `Lekha (hi-IN)` | n/a | `rate` | Free. Server mode sends audio to the browser vendor ([MDN](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition)) |

Other STT details:

- Sarvam realtime STT takes 16 kHz or 8 kHz mono PCM. It emits `vad.speech_start` and `vad.speech_end`. `silence_duration_ms` defaults to 1000 and `min_speech_duration_ms` to 250 ([realtime API](https://docs.sarvam.ai/api/api-guides-tutorials/speech-to-text/realtime-api.md)). 8 kHz support covers phone-quality audio.
- Deepgram's Flux, which detects end of turn, covers `hi` but not `mr` ([models](https://developers.deepgram.com/docs/models-overview)).
- Deepgram Nova-3 `language=multi` lists both `hi` and `mr` ([code-switching](https://developers.deepgram.com/docs/multilingual-code-switching)). One community thread reports Hinglish misrecognition in live Hindi streaming ([LiveKit forum](https://community.livekit.io/t/livekit-deepgram-stt-not-understanding-hindi-voice-real-time-issue/989)). That's anecdotal.
- Cartesia's newest STT is in flux. One search snippet called Ink-2 English-only, but the current model page lists `en, fr, hi, ja, es` ([STT models](https://docs.cartesia.ai/build-with-cartesia/stt-models.md)). Trust the model page.

**Not found in any doc:** latency numbers for Sarvam STT or TTS, or Cartesia time-to-first-audio. No provider documents accuracy on elderly speech. Treat both as unknowns that block 0 measures.

### Measured on Cartesia (29 Nov, 09:00 IST, via the Cartesia connector)

Sonic 3.6 generated each clip, and Ink transcribed it back. Synthetic speech is cleaner than a real elder's voice, so treat a pass here as necessary, not sufficient. The clips are in [audio-samples/](audio-samples/).

| Input | Model | Transcript back | Verdict |
|---|---|---|---|
| Hindi guide line, Sneha voice, speed 0.85, 16 kHz | `ink-2` stream | "Deccan Queen, सुबह सात बजकर पंद्रह मिनट पर। AC chair car में पैंतालीस सीटें खाली हैं…" | Near-perfect. English words come back in Latin script. |
| Marathi guide line, Tanvi voice, 0.85, 16 kHz | `ink-preview` stream | "Deccan क्वीन सकाळी सात वाजून पंधरा मिनिटांनी. एसी चेअर कारमध्ये पंचेचाळीस जागा रिकाम्या आहेत…" | Near-perfect. **Marathi streaming STT works on `ink-preview`.** |
| same Marathi clip | `ink-whisper` batch | "…45 जागारी का मैहित, हिर्वया खुणेचा हाँ डबा डबा" | Poor. Don't use for Marathi. |
| "पुणे से मुंबई… कल की… टिकट चाहिए", speed 0.6, **8 kHz** | `ink-2` stream | "पूना से मुंबई। कल की ticket चाहिए।" | Good. "पुणे" became "पूना", so the alias table must map it. |
| "उद्याचं तिकीट पाहिजे, पुण्याहून मुंबईला", 0.6, 8 kHz | `ink-preview` stream | "उद्याच तिकीट पाहिजे पुण्याहून मुंबईला" | Good. |
| "हाँ" alone (0.64 s) | `ink-2` / `ink-preview` / `ink-whisper` | "Huh." / empty / "हा" | **Fails on both streaming models.** |
| "AC" alone (0.88 s) | `ink-2` / `ink-preview` | empty / "AC," | Unreliable. |

**Second probe: 16 user utterances** (male voices, speed 0.7, 8 kHz, transcribed by `ink-2` for Hindi and `ink-preview` for Marathi). Every one is in [golden-utterances.json](../design/golden-utterances.json).

- Hindi full sentences: 8 of 8 came back usable. Script varies per clip: "Pune से Mumbai" in one, "पुणे से मुंबई" in another.
- Marathi full sentences came back clean. Short commands broke:
  - "हळू बोला" became "हड़ू बोला".
  - "सदुसष्ट वर्षं" became "67 વર્ષ", with the second word in Gujarati script.
  - "थांबा" became Latin "Thumba".
- A rule matcher ([probes/match_probe.py](probes/match_probe.py)) maps **30 of 30** real transcripts (20 first, then 10 harder ones: dates, choices, English numbers, Gurmukhi-script output and spoken secrets) to the right slot or intent after normalisation. Normalisation means: both scripts, ळ/ड़ folding, digits, Latin command spellings, and one-letter slips. The first run scored 19 of 20 because Python's `\b` doesn't fire after a Devanagari vowel sign like `े`. Use `(?=\s|$)` in the real parser.
- **Safety consequence:** voice "stop" isn't reliable in Marathi, because "थांबा" came back as "Thumba". The visible stop button is the guarantee. Voice stop is a convenience.

What this changes:

- **One-word answers need a design, not just a model.** Each yes/no step matches a closed set fuzzily ("haan", "हा", "हाँ", "huh", "ha", "जी", "हो"). An empty transcript on a yes/no step opens the tap choices at once instead of reprompting. Saathi phrases its questions to invite longer answers, for example "हाँ, सही है" in place of a bare "हाँ". Run the same one-word clips through Sarvam and Deepgram in block 0, because a single provider failing here doesn't predict the others.
- **Cartesia has speech-rate control after all.** The Cartesia connector's `text_to_speech` takes `speed` from 0.6 to 1.5. The 0.85 and 0.6 clips above used it. The docs pages I read earlier didn't mention it.
- **Native Marathi voices exist on Cartesia.** Listing `mr_IN` voices returns Sayali, Asha, Tanvi and Manasi, all female and all tagged with accent "konkani". Listen before choosing. A Konkan-coast accent may not sound like Pune to a Pune elder (guess).
- **Hindi female voices on Cartesia** include Sneha ("gentle and reassuring"), Meera, Neha and Siya. There's one male Hindi voice, Rohan. No voice is described as elderly. A search for "elderly" returned none.
- **Cartesia spend today (estimated):** about 6,000 credits in total. That's 56 rendered demo clips (285 s of audio, about 3,700 credits at roughly 13 characters per second), about 40 probe TTS clips (about 1,300), and about 45 short STT calls (about 700 at 3 credits/s on Ink-2, or 1/s on ink-whisper). The usage API returned no data, so this comes from the calls made, not from Cartesia's ledger. For scale, Cartesia's Free plan is 20K credits a month ([pricing](https://cartesia.ai/pricing)).

### Recommended chain per language

| | STT | TTS |
|---|---|---|
| Hindi | Sarvam `saaras:v4` (`codemix`) **or** Deepgram-India Nova-3 `hi` with `mip_opt_out` (block 0 decides) → Cartesia `ink-2` → browser `hi-IN` | Sarvam `bulbul:v4-flash` pace 0.85 → Cartesia Sonic 3.6 `hi` speed 0.85 → pre-recorded clip → browser `Lekha` |
| Marathi | Sarvam `saaras:v4` `mr-IN` **or** Deepgram-India Nova-3 `mr` (block 0 decides) → Cartesia `ink-preview` | Sarvam `bulbul:v4-flash` → Cartesia Sonic 3.6 `mr` → **pre-recorded clip** |

Sarvam is still first because it's the only provider documented for both languages in both directions. But it's a pick from the docs. Cartesia is the only provider we've actually run. If Sarvam's block-0 run is worse than the Cartesia results in the table above, swap the order. Cartesia alone covers both languages too, with `ink-2` for Hindi and `ink-preview` for Marathi. Note that `ink-preview` is a preview model and may change.

The pre-recorded clips are the key de-risk. Saathi's lines in the demo flow are known in advance. Render them once, commit them, and scripted mode plays them with no key. That fixes Marathi, which the browser can't speak on our test Mac (measured).

**Which provider renders the committed clips.** Use Cartesia, not Sarvam.

- Sarvam's terms bar exploiting audio output "as isolated files, audio samples, or sound libraries" except as its Product-Specific Terms allow, and free-tier output may be non-commercial only ([Sarvam ToS §10.2](https://www.sarvam.ai/terms-of-service)). We couldn't find those Product-Specific Terms.
- Cartesia's terms say it "does not claim ownership of" outputs. They allow use outside the service subject to the Acceptable Use Policy, with commercial use depending on the subscription tier ([Cartesia ToS §5.3, §4.1](https://cartesia.ai/terms)).
- A non-commercial hackathon demo looks fine under Cartesia's wording (inferred, not legal advice).

### Cost per minute

- **Sarvam:** STT ₹0.49 per minute of audio sent. TTS at roughly 800 characters per spoken minute (guess) × ₹2 per 1k is about ₹1.6 per minute of Saathi speech.
- **Fallbacks:** Deepgram is $0.0048/min. Cartesia is about 800 credits per spoken minute, roughly $0.03 at Scale overage (derived from [pricing](https://cartesia.ai/pricing)).
- **A 4-minute booking** costs about ₹5 on Sarvam (guess: 1 minute of user voice sent, 2 minutes of Saathi speech).
- **Spend control:** audio leaves only inside a listening window after Saathi asks something, never from an always-open mic. That cuts cost and is a privacy win.

### Listening window, not a per-frame voice gate

The original idea was to send only the frames the browser's voice detector marks as speech. That conflicts with model-based turn detection, which needs the trailing silence to decide the turn is over. The resolution:

- **The mic stream opens only in a listening window.** That's after Saathi finishes a question, or when the user presses बोलें. Every frame in the window is sent, silence included, so the provider's turn model works.
- **The window closes on the first of:** `turn.end` (or Sarvam's `vad.speech_end`), 16 s with no speech, the user pressing रुको, or reaching a sensitive step.
- **Outside the window, nothing leaves the device.** The mic pill turns grey. The privacy claim becomes "Saathi only listens right after it asks you something", which is still true and easy to see.
- **Cost stays small.** One answer window is about 10 s (guess). At Cartesia's 3 credits per second that's about 30 credits, and at Sarvam's ₹0.49 per minute about ₹0.08.

### Keyterm boosting

- Cartesia's turns endpoint takes a `keyterm` parameter ([reference](https://docs.cartesia.ai/api-reference/stt/turns/websocket.md)). Deepgram sells Keyterm Prompting as an add-on at $0.0013/min streaming ([pricing](https://deepgram.com/pricing)).
- Pass the station and train names on screen: Pune, CSMT, Dadar, Deccan Queen and the class codes. The probe turned "पुणे" into "पूना", which a keyterm might prevent (guess). The alias table still catches it either way.
- Whether keyterms work for Hindi and Marathi isn't documented for either provider. Test in block 0.

### Pipecat or LiveKit Agents, or a thin custom pipeline?

Go thin and custom. That's about 250 lines of server.

- Sarvam's own guide says its realtime STT isn't in the released Pipecat package yet and sits on a feature branch ([Sarvam Pipecat guide](https://docs.sarvam.ai/api/integration/pipecat-production-guide)).
- Our turn-taking lives in the browser: the mic button, the "listening" state, barge-in and tap fallbacks. Pipecat would add a Python runtime and a transport layer we'd have to re-skin.
- Each turn is short request and response ("haan", "AC"). A turn-based proxy is enough. Streaming TTS matters more than streaming STT for perceived speed (inferred).

### Pipeline shape

```
browser mic (AudioWorklet, 16 kHz PCM, echoCancellation)
  → listening window (opens after Saathi finishes asking; hard mute on sensitive steps)
  → WS /voice → server STT chain → transcript
  → redact() → NLU (rules first; LLM if key) → slots
  → flow state machine (browser) → next step text {hi, mr}
  → server TTS chain (streamed) → browser plays; barge-in stops playback
```

---

## 5. Turn-taking for elders

| Need | Design |
|---|---|
| Know when to talk | After each question, Saathi plays a soft chime and the mic pill turns red with "माइक चालू". It also shows a big tap-to-talk button. |
| Slow speech | TTS pace 0.85 by default (Sarvam `pace`). Saying "धीरे बोलो" or flipping a setting gives 0.75. Browser fallback uses `rate=0.85`. |
| Pauses mid-sentence | **If Cartesia is the STT:** use its turn endpoint (`/stt/turns/websocket`) with the documented **Patient** preset: start 0.8, eager end 0.3, end 0.1, `end_timeout_ms` 8000. It decides end of turn with a model rather than a fixed silence timer, and sends `turn.resume` when the user keeps talking after a pause ([turns guide](https://docs.cartesia.ai/use-the-api/stt/turns.md), [reference](https://docs.cartesia.ai/api-reference/stt/turns/websocket.md)). It covers `ink-2` (Hindi) and `ink-preview` (Marathi). Discard a `turn.end` with an empty transcript, as the docs say to. **If Sarvam is the STT:** set `silence_duration_ms` to 1500 instead of the 1000 default. Neither provider publishes turn-end latency or per-language turn quality, so block 0 should time `turn.end` on the slow 8 kHz clips. |
| Silence | After 8 s, one gentle reprompt. After 16 s, show the tap choices and stop listening. The mic never stays open with nobody speaking. |
| "Phir se bolo" | A closed-set intent (`phir se`, `dobara`, `kya bola`, `पुन्हा`, `परत सांगा`) replays the cached last clip. No new TTS call. |
| Barge-in | Voice barge-in stops TTS on Cartesia's `turn.start` (or Sarvam's `vad.speech_start`), relying on `echoCancellation`. Raise `start_threshold` toward 0.9 if speaker echo triggers it. A **रुको** button always works, and it is the real guarantee: spoken "थांबा" came back as "Thumba" in our probe. If laptop speakers cause false barge-ins in testing, turn voice barge-in off. Test it first, don't assume. |
| Confirm what was heard | Confirm only values that are costly if wrong: cities, date, class, names and age. "पुणे से मुंबई, कल 30 नवंबर। सही है?" Don't confirm "haan". |
| One-word answers | Each step declares its expected closed set (`haan/nahi`, `AC/sleeper`, `kal/parso`, `1/2/3`). Match that first, before NLU. Never reject short audio. 250 ms minimum speech is enough for "haan" (inferred). |
| Noise / low confidence | An empty or garbled transcript leads to the "didn't catch" state, with the same question shown as big tap choices. |

---

## 6. Guardrails and planner

**Data shape first.** The flow is a table, not branching code. [../design/SCRIPT.md](../design/SCRIPT.md) section 1 has the canonical `Step` type, and the 17 steps the prototype runs. The sketch below is the earlier draft and shows the same idea.

```ts
type Critical = 'payment' | 'otp' | 'password' | 'confirm_booking' | 'delete';
type Step = {
  id: 'from' | 'to' | 'date' | 'search' | 'pick_train' | 'pick_class'
     | 'passenger' | 'review' | 'login_password' | 'payment';
  screen: 'search' | 'results' | 'passenger' | 'review' | 'login' | 'payment';
  target: string;                 // CSS selector to spotlight
  say: { hi: string; mr: string }; // template, slots interpolated
  expects: { kind: 'slot'; slot: SlotName } | { kind: 'choice'; options: string[] } | { kind: 'tap' };
  critical?: Critical;
  sensitive?: boolean;            // mic hard-muted while on this step
};

// The only thing the LLM (or rule parser) returns, one per turn:
type PlannerOut =
  | { action: 'fill';    slot: SlotName; value: string; confirm: boolean }
  | { action: 'choose';  option: string }
  | { action: 'repeat' } | { action: 'slower' } | { action: 'help' }
  | { action: 'unknown' };
```

**Grounding.** Ground on the state machine, not a DOM snapshot. Each mock screen is ours, so the current `Step` is the ground truth. The LLM sees only `{step.id, step.expects, transcript}` and returns one `PlannerOut` as JSON. It can't name a target or a next screen. A DOM snapshot would only be needed for option (b).

**Stopping, enforced in code.**

1. `guard(step, out)` runs after every planner call. If `step.critical` is set, the result is forced to `{action:'stop', reason: step.critical}`, whatever the LLM returned.
2. Saathi never clicks anything. The user taps every button. Saathi only highlights, speaks and fills plain fields like name and age after confirming.
3. On `sensitive` steps (password, OTP), the browser mic module drops frames before they leave the device. The server also refuses audio tagged with a sensitive step id. That's two independent checks.
4. `redact()` runs on every transcript before NLU, logs or storage. It masks 4 to 8 digit runs near "OTP", 12-digit Aadhaar patterns and 13 to 19 digit Luhn-valid card numbers.
   - **Measured:** STT returns spoken secrets as **number words, not digits**. Examples: "मेरा otp है चार, पाँच, आठ, दो", an Aadhaar read as "एक, दो, तीन … शून्य, एक, दो", and Marathi "ओटीपी" in Devanagari.
   - A digit-only regex misses all three. So `redact()` first folds Gurmukhi and Gujarati letters to Devanagari, converts Hindi, Marathi and English number words to digits, and joins digit runs. Only then does it match.
   - The cue list includes "otp", "ओटीपी", "pin", "पिन", "आधार", "card" and "password".
   - [probes/match_probe.py](probes/match_probe.py) masks all three secrets and leaves train numbers, ages and dates alone.
   - Mobile numbers are left unmasked, because the booking form needs one. Still keep them out of logs.
5. A test walks the whole flow with a planner stub that always says "go ahead". It asserts the flow ends at `payment` with `stop` and never emits a fill on a critical or sensitive step.

**What Saathi says when it stops.** The final wording is in [../design/SCRIPT.md](../design/SCRIPT.md) as two short turns, and it's rendered as `15a_payment_stop` and `15b_payment_otp` in both languages.

- **Payment, turn 1:** "यहाँ से पैसे का काम है। मैं यहाँ रुक रही हूँ। भुगतान आप ख़ुद, ध्यान से कीजिए।" / "इथून पुढे पैशांचं काम आहे. मी इथे थांबते. पेमेंट तुम्ही स्वतः, सावकाश करा."
- **Payment, turn 2:** "OTP या PIN किसी को मत बताइए, मुझे भी नहीं। चाहें तो पहले बेटे को दिखा दीजिए।" / "OTP किंवा PIN कुणालाही सांगू नका, मलाही नाही. हवं तर आधी मुलाला दाखवा."
- **Password:** "यूज़रनेम और पासवर्ड आप ख़ुद टाइप कीजिए। तब तक मैं माइक बंद रख रही हूँ।" / "युजरनेम आणि पासवर्ड तुम्ही स्वतः टाइप करा. तोपर्यंत मी माइक बंद ठेवते."

**No-key mode.**

- The rule parser follows the matching tables and normalisation rules in [../design/SCRIPT.md](../design/SCRIPT.md) section 3. That covers city aliases in both scripts, relative dates, yes/no and commands. [probes/match_probe.py](probes/match_probe.py) is a working sketch that passes all 20 golden transcripts.
- A **"डेमो चलाएँ"** button plays the whole flow with pre-recorded audio and simulated taps. It works even with no mic.

---

## 7. Privacy design

| Setting (UI) | Default | How code enforces it |
|---|---|---|
| Save my voice recordings | **Off, locked** | The server has no code path that writes audio. Buffers are dropped once STT returns. No volume is mounted. A test greps `server/` for `fs.write` and fails on any hit outside the transcript store. |
| Keep what I said (text) | This session only | Kept in an in-memory `Map` keyed by session. Options are "session only", "24 hours" or "never". A TTL sweep runs every minute. |
| Delete my data | Button | Calls `DELETE /api/session`, which clears the Map entry and `localStorage`. Saathi speaks "सब मिटा दिया" to confirm. |
| Who hears my voice | Shown, not hidden | Lists each active provider with its purpose, for example "Sarvam AI, voice to text". In no-key mode it says "your browser's speech service". |
| Passwords, OTP, Aadhaar, card numbers | **Always protected** | The mic hard-mutes on sensitive steps, `redact()` runs before storage or LLM, and Saathi tells the user to type these themselves. |
| Mic indicator | Always | A red pill reads "माइक चालू", with a chime when the mic opens and closes. The UI derives it from the real `MediaStreamTrack.enabled` state, not a flag. |
| Trusted contact (optional) | Off | Name and number are stored in `localStorage` only. At the stop screen, a "बेटे को भेजें" `wa.me` link pre-fills a summary. The user taps send. Cheap to add. |

**We can honestly claim in the deck:**

- Saathi does not store voice recordings.
- Saathi never listens on password or OTP steps, and masks card, Aadhaar and OTP numbers in text.
- Transcripts are memory-only and deletable.
- Saathi never clicks Pay or Confirm.
- You can see which company processes your voice.

**What the providers do with audio** (read 29 Nov):

| | Trains on your data by default? | Retention | Where |
|---|---|---|---|
| Sarvam | Yes. Privacy Policy says the default is opt-in to training, with opt-out in account settings. The ToS says training is "subject to your consent". The two documents disagree. | Inputs and outputs are "user-configurable (default: 30 days after last access)" | "may be transferred to and processed in" the US and EU. India storage applies only to a few categories ([Privacy Policy](https://www.sarvam.ai/privacy-policy)) |
| Cartesia | Yes. The ToS grants a "perpetual" license to inputs and outputs for training. You can opt out via a form, going forward only ([ToS §5.3](https://cartesia.ai/terms), [Privacy](https://cartesia.ai/legal/privacy)) | No period stated. A Zero Data Retention option exists in the DPA ([DPA §13](https://cartesia.ai/legal)) | "designed for users in the United States only"; services run from the US |
| Deepgram | Yes, "Participation is the default". **Opt out per request with `mip_opt_out=true`**, set in our code ([your data](https://developers.deepgram.com/trust-security/your-data), [MIP](https://developers.deepgram.com/docs/the-deepgram-model-improvement-partnership-program)) | Default: "Retained to improve our models", no duration. With opt-out: kept "only for the duration needed to process the request" | Global endpoint runs in the US. **India endpoint `api.in.deepgram.com`**: "hosted within India". Whisper is excluded there, and Nova is implied but not named ([regional endpoints](https://developers.deepgram.com/reference/regional-endpoints)) |

**Privacy-first STT option.** This is the strongest claim available, and it can be enforced in code.

- Send the user's voice only to `wss://api.in.deepgram.com` with `mip_opt_out=true` on every request.
- Then the deck can say "your voice is processed in India and not kept or trained on", backed by two lines of code and Deepgram's own pages.
- TTS sends only Saathi's own text, not the user's voice, so its provider matters less. Strip passenger names from TTS text where we can.
- Two things are unverified, and one block-0 request settles both. Is Nova-3 `hi`/`mr` served on the India endpoint? Does `mip_opt_out` hold there? Check Usage > Logs after the request.
- If both hold and Hindi and Marathi accuracy is close to Sarvam's, make Deepgram-India the primary STT. Privacy is a judged, visible feature. A small accuracy gap is worth it. A large one isn't.

**Actions before recording:**

- Opt out of training on the Sarvam account (settings) and on Cartesia (`play.cartesia.ai/privacy/data-controls`).
- Set Sarvam's content retention to the minimum it allows.
- Ask Cartesia whether Zero Data Retention applies to your plan.

Then the privacy screen can truthfully say "we asked our providers not to train on your voice". Without those steps it can't.

**Privacy screen copy has to match.** "Saathi saves nothing" is true for our server. It's false for the providers. The provider row must say what happens there, for example "Sarvam AI: रख सकता है 30 दिन तक". The mockups are updated to match.

**We can't claim:**

- That the providers don't retain audio. Sarvam keeps content 30 days by default, and Cartesia states no limit.
- That data stays in India. Sarvam may process it in the US or EU, and Cartesia runs from the US.
- DPDP Act compliance, end-to-end encryption, or "private" Web Speech. MDN says some browsers send recognition audio to a server ([MDN](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition)).
- That the mock reflects IRCTC's own privacy.

---

## 8. Files, compose and env

```
saathi/
  docker-compose.yml
  Dockerfile                  # node:20-alpine, multi-arch, no native deps
  .env.example
  README.md                   # 3 commands, screenshots, privacy summary
  server/
    package.json              # deps: ws (only)
    server.js                 # static files, /api/config, /api/session, WS /voice
    providers/
      stt.js                  # sarvam | deepgram adapters + fallback chain
      tts.js                  # sarvam | cartesia adapters + fallback chain
      nlu-llm.js              # optional; JSON-only PlannerOut
    privacy.js                # redact(), session store with TTL, delete
  web/
    index.html                # phone frame + mock app + Saathi overlay
    app.css
    js/
      flow.js                 # Step table (the state machine) + guard()
      screens.js              # mock booking screens, sample train data
      saathi.js               # overlay: captions, spotlight, states
      mic.js                  # AudioWorklet capture, VAD gate, sensitive mute
      nlu-rules.js            # no-key parser (hi + mr)
      fallback-speech.js      # Web Speech STT/TTS
      demo.js                 # scripted autoplay
    audio/{hi,mr}/*.mp3       # pre-rendered lines for scripted mode
  scripts/
    probe-voice.mjs           # measures provider latency on sample clips
    render-lines.mjs          # renders audio/ from flow.js text
  test/
    flow.test.mjs             # guard never crosses critical; ends at payment
```

```yaml
# docker-compose.yml
services:
  saathi:
    build: .
    ports: ["${PORT:-8080}:8080"]
    env_file:
      - path: .env
        required: false       # Compose 2.24+; app starts with no .env
    restart: unless-stopped
```

`env_file` with `required: false` needs Compose 2.24.0+ and is skipped silently when the file is missing ([Docker docs](https://docs.docker.com/compose/how-tos/environment-variables/set-environment-variables/)). The README should state that minimum version.

```
# .env.example
SARVAM_API_KEY=
DEEPGRAM_API_KEY=
CARTESIA_API_KEY=
LLM_API_KEY=            # optional; planner uses rules without it
LLM_PROVIDER=           # open question, see section 11
SAATHI_DEFAULT_LANG=hi  # hi | mr
TRANSCRIPT_TTL_MIN=0    # 0 = session only
```

`/api/config` returns which keys are set, as booleans only. The UI shows a "key not set" chip per provider.

Mic note: `getUserMedia` needs a secure context. `http://localhost` qualifies, but `http://<LAN-IP>` doesn't ([MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia), [secure contexts](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Secure_Contexts)). Judges on localhost are fine. Testing on a real phone needs HTTPS (a tunnel) or `adb reverse`.

---

## 8b. Submission mechanics, measured 29 Nov

**Docker on this Mac.**

- The Docker CLI is 29.9.3 from Homebrew. The `docker compose` plugin is **not** installed, so `docker compose up` fails here. The standalone `docker-compose` 5.7.0 works.
- Fix before the fresh-clone test: install the Compose plugin, or add `"cliPluginsExtraDirs": ["/opt/homebrew/lib/docker/cli-plugins"]` to `~/.docker/config.json`. Judges type `docker compose`, so test with that exact command. **Verified:** with a temporary `DOCKER_CONFIG` holding only that line, `docker compose version` printed "Docker Compose version 5.7.0". Your real `~/.docker/config.json` (which holds only `auths`) was not changed.
- The daemon is Colima, which was stopped. I started it for the probe and stopped it again.

**Optional `.env` proven.** A throwaway compose file with `env_file: [{path: .env, required: false}]` started with no `.env` and logged `SARVAM=unset`. With a `.env` it logged the value.

**Cold build time.** A `node:20-alpine` image (194 MB) went from `up --build` to serving the page in **10 s** on this connection. It logged "key not set" with no `.env`.

**Bind mounts came up empty.** A folder bind-mounted from `/private/tmp` was empty inside the container, so the page returned 404. My guess is that Colima shares only the home folder by default. Rule: the Dockerfile `COPY`s everything, and compose uses no bind mounts.

**Browser speech fallback in Chrome 158**, measured headless:

| | `hi-IN` | `mr-IN` |
|---|---|---|
| Server recognition | available | available |
| On-device recognition | **downloadable** | timed out after 3 s (unknown) |

- The no-key fallback sends audio to the browser vendor's service unless on-device is used. The privacy screen must say "your browser's speech service" in that mode.
- On-device Hindi can be installed (`SpeechRecognition.install`), which would make the Hindi no-key path private. Worth trying if time allows. It's not needed for the demo.
- The in-app Chromium pane reported on-device as "unavailable" for both, so results differ between browsers.

## 9. Build plan

Measured clock: it was 09:08 IST on **Sunday** 29 Nov when this was written. That leaves about 38 working hours. This plan assumes you start at 10:00 today and work alone. Each block ends in a check.

| Block (IST) | Work | Done when |
|---|---|---|
| Sun 10:00 to 11:30 | `probe-voice.mjs`: run the same clips as the Cartesia table (guide lines, slow 8 kHz requests, bare "हाँ" and "AC") through Sarvam, Deepgram global, and Deepgram India (`api.in.deepgram.com`, `mip_opt_out=true`). Add 2 real recordings of an older relative if you can. Time to first byte per call. | A table like the Cartesia one, for all three providers. The STT order is confirmed or swapped. |
| 11:30 to 13:00 | Skeleton: Dockerfile, compose, `server.js`, phone frame, `/api/config`, key chips. | Measured: `docker compose up` with no `.env` shows the home screen. |
| 13:00 to 17:00 | `flow.js` table + `guard()` + `flow.test.mjs`. Five mock screens with sample data, including the berth-preference and insurance fields. | The test passes. Tapping through by hand reaches payment. |
| 17:00 to 21:00 | Saathi overlay in the chosen UI direction. Rule NLU with the alias table (पूना → Pune) and the fuzzy yes/no set. Scripted demo. Reuse the 52 clips already rendered in `design/audio/`, and port the logic from `design/prototype.html`. | Measured: the full flow runs with no keys, in Hindi and Marathi. |
| 21:00 to 23:00 | `mic.js` VAD gate and the sensitive-step mute. | Mic frames stop leaving the browser on the password step (checked in the network panel). |
| Sun 23:00 to Mon 07:00 | Sleep. | |
| Mon 07:00 to 11:00 | STT/TTS chains, streaming TTS, barge-in and रुको. | Live voice books end to end with keys. Removing a key falls back to the next provider. |
| 11:00 to 13:00 | Privacy screen, redaction, delete, trusted-contact link. Opt out of provider training. | A redaction unit test passes. Delete clears the store (read back). |
| 13:00 to 14:30 | Fresh-clone test in a clean folder: no `.env`, a different port, the mic denied, and Firefox. | Each case shows the app and a usable flow. |
| 14:30 to 17:30 | Record the demo. Use an external mic, do 3 takes, cut to 3:00 or less, upload to YouTube as public or unlisted. | A public link that plays in a logged-out window. |
| 17:30 to 20:30 | Finish the deck draft in `research/deck/` (fill links, team) and the README draft in `research/README.draft.md`. Run its checklist. Make the repo public. | Someone else clones and runs it from the README alone. |
| 20:30 to 23:59 | Buffer. Submit by 22:00. | Submitted. |

---

## 10. Risks and de-risks

| Risk | Likelihood | De-risk |
|---|---|---|
| Judges have no keys, a blocked mic, or Firefox. MDN and caniuse show Firefox SpeechRecognition disabled by default ([caniuse](https://caniuse.com/speech-recognition)). | High | Use the scripted demo with pre-recorded audio and tap-only paths. The first screen works with no mic. |
| No Marathi browser voice (measured on our Mac). | High | Pre-recorded Marathi clips. |
| Audio won't play before a user tap. **Measured:** in Chrome 158 with default settings, `new Audio().play()` without a tap fails with `NotAllowedError`. The in-app preview browser *allowed* it, so testing there hides the problem. Chrome allows sound once the user has clicked or tapped on the site ([Chrome autoplay policy](https://developer.chrome.com/blog/autoplay), [MDN autoplay guide](https://developer.mozilla.org/en-US/docs/Web/Media/Autoplay_guide)). | High | The first screen has a "शुरू करें" tap that unlocks audio. The "डेमो चलाएँ" button counts as that tap too. Never auto-start the demo on page load. Test the first sound in real Chrome, not the preview pane. |
| STT mishears elderly speech on camera. | Medium | Confirm-what-was-heard flow, retakes, and tap fallbacks visible on video. |
| Bare one-word answers come back empty or wrong. Measured on Cartesia: "हाँ" became "Huh." or nothing. | High | Fuzzy closed-set match per step. An empty result on a yes/no step shows the tap choices at once. Questions invite longer answers. |
| Laptop speaker echo triggers barge-in. | Medium | Enable `echoCancellation`, use the रुको button, and turn voice barge-in off if testing shows false triggers. |
| "kal" means a different date on 1 or 2 Dec. | Medium | Generate sample trains relative to today's date. |
| `docker compose` plugin missing on your Mac (measured), so your fresh-clone test uses a different command than judges. | High | Enable the plugin (section 8b) before the fresh-clone test. |
| Docker build fails on ARM or x86. | Low | Use `node:20-alpine` with no native modules. Test on both if possible. |
| Credits run out before 2 Dec. | Low | Judges' runs are keyless anyway. Recording happens with your keys. |
| Trademark complaint. | Low | No logos, a "demo" label, and a disclaimer footer. |

---

## 10b. Accessibility audit of the prototype (measured 29 Nov)

The prototype was measured in the browser in all three directions, on the "tap the class" step and the "age, misheard" step. The thresholds are WCAG 2.2 [2.5.8 Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) at 24×24 px (AA), [2.5.5 Target Size (Enhanced)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html) at 44×44 px (AAA), and text contrast of 4.5:1 (AA) or 7:1 (AAA).

| Check | B+C | A | C | Verdict |
|---|---|---|---|---|
| Smallest Saathi button | 45 px (age chips); main buttons 79×107 | 45; main 61×108 | 45; main 61×99 | All pass 44 px (AAA) |
| Caption size and contrast | 22 px, 14.7:1 | 19 px, 15.5:1 | 19 px, 15.5:1 | Pass AAA |
| Button label contrast | 5.5 to 21:1 | same | same | Pass AA. The coloured buttons (mic, stop) miss AAA 7:1 |
| Button label size | 17 px | 14 px → **fixed to 17 px** | 14 px → **fixed to 17 px** | 17 px is still small for elders. Consider 19 px or more in the build |
| Mock app placeholder text | 2.36:1 → **fixed to 4.97:1** | same | same | Now passes AA |
| Mock age field height | 38 px | 38 px | 38 px | Below 44 px, but it passes under 2.5.5's "equivalent target" exception because Saathi's 45 px age chips set the same value |

**Design rule that follows.** Whenever Saathi spotlights a small target in the underlying app, it should also offer an equivalent large control in its own card. That means chips, or a big "दबाइए" button that triggers the same action. Then elders never have to hit a 38 px field. B+C already does this for answers. Add it for tap steps in the build.

**Small screens (measured).** 408 checks: 3 directions × 4 sizes (390×844, 360×800, 360×640, 320×568) × 17 steps × 2 languages. Each check covered caption overflow, buttons inside the card, and the spotlight target visible above the card.

- **First run: a real bug.** At 360×640 the "Search Trains" and "Continue" targets sat *behind* the card, so Saathi said "tap the orange button" while it was covered.
- **The cause was two things.** The scroll spacer was sized in `vh`, which follows the viewport rather than the phone. And the centring ignored that the card overlaps the bottom 18 px of the app pane. Two earlier fixes assumed a scroll-timing problem and changed nothing. Printing the geometry is what found the real cause.
- **After the fix:** B+C passes all 136 of its cases. A and C each overflow by about 9 px on the payment stop at 320×568, in both languages, and the caption still scrolls.
- **Rerun both checks** with [probes/prototype_checks.js](probes/prototype_checks.js): `checkLayouts()` and `await checkFlowReachesPayment('mr')`. Paste the file into DevTools on the served prototype. The flow check needs up to about 120 s, because stubbed audio still waits for the prototype's pauses.
- **Build rule:** compute the spotlight scroll after the card is laid out. Size spacers from the app pane in px. Centre the target in `min(app height, card top − app top)`. Re-run this check before recording.

## 11. Open questions for you

1. **Planner LLM.** You listed no LLM credits. Which provider and key do we use for NLU, or do we ship rules-only plus an optional LLM?
2. **UI direction.** Which of A Coach Bar, B+C, or C Spotlight? You can switch between them live in `design/prototype.html`. I recommend B+C.
3. **Saathi's voice.** Female or male, and does Saathi use "सुन रही हूँ" or "सुन रहा हूँ"? This changes every Hindi line. Listen to [the Hindi sample](audio-samples/cartesia_hi_sneha_0.85.wav) and [the Marathi sample](audio-samples/cartesia_mr_tanvi_0.85.wav) first. Does the Marathi one sound right to a Pune ear, given Cartesia tags all its Marathi voices "konkani"?
4. **Pre-recorded clips.** I recommend rendering them with Cartesia, whose terms say it doesn't own outputs. Sarvam's terms restrict standalone audio samples. Is a public repo of Cartesia clips acceptable to you, given its terms tie commercial use to the plan tier?
5. **Team.** Is it just you? The plan assumes one person starting 10:00 IST on Sunday.
6. **Demo persona.** Should the video use a real elderly relative's voice? That would be the strongest proof, if they consent.
7. **Language switching.** Should the user be able to switch mid-flow ("मराठीत बोला"), or pick once at start? Picking once is cheaper.
8. **Trusted contact.** Keep the WhatsApp link, or cut it to save an hour?

---

## Sources

- Sarvam: [pricing](https://docs.sarvam.ai/api/getting-started/pricing), [Saaras](https://docs.sarvam.ai/api/api-guides-tutorials/models/saaras), [Bulbul](https://docs.sarvam.ai/api/api-guides-tutorials/models/bulbul), [realtime STT](https://docs.sarvam.ai/api/api-guides-tutorials/speech-to-text/realtime-api.md), [TTS WebSocket](https://docs.sarvam.ai/api/api-guides-tutorials/text-to-speech/streaming-api/web-socket.md), [Pipecat guide](https://docs.sarvam.ai/api/integration/pipecat-production-guide)
- Deepgram: [models](https://developers.deepgram.com/docs/models-overview), [code-switching](https://developers.deepgram.com/docs/multilingual-code-switching), [TTS models](https://developers.deepgram.com/docs/tts-models), [pricing](https://deepgram.com/pricing)
- Cartesia: [STT models](https://docs.cartesia.ai/build-with-cartesia/stt-models.md), [Sonic](https://docs.cartesia.ai/build-with-cartesia/tts-models/latest.md), [pricing doc](https://docs.cartesia.ai/pricing.md), [pricing page](https://cartesia.ai/pricing)
- Browser: [SpeechRecognition](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition), [Using Web Speech](https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API/Using_the_Web_Speech_API), [caniuse SR](https://caniuse.com/speech-recognition), [caniuse synthesis](https://caniuse.com/speech-synthesis), [getUserMedia](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia)
- Android: [budtmo/docker-android](https://github.com/budtmo/docker-android), [HQarroum/docker-android](https://github.com/HQarroum/docker-android), [emulator acceleration](https://developer.android.com/studio/run/emulator-acceleration), [a11y service](https://developer.android.com/guide/topics/ui/accessibility/service)
- IRCTC: live site observed 29 Nov 2026; [PIB on captcha](https://pib.gov.in/PressReleasePage.aspx?PRID=1705483); [Business Standard](https://www.business-standard.com/india-news/irctc-deploys-ai-solution-to-curb-illegal-booking-blocks-3-5-cr-fake-ids-125060401414_1.html); [MakeMyTrip guide](https://www.makemytrip.com/railways/irctc-info/irctc-next-generation-eticketing-system.html); [Scroll guide](https://scroll.in/announcements/933210/how-to-book-e-tickets-on-irctc-step-by-step-easy-guide)
- Docker: [env_file required:false](https://docs.docker.com/compose/how-tos/environment-variables/set-environment-variables/)
- Provider terms and privacy: [Sarvam ToS](https://www.sarvam.ai/terms-of-service), [Sarvam privacy](https://www.sarvam.ai/privacy-policy), [Cartesia ToS](https://cartesia.ai/terms), [Cartesia privacy](https://cartesia.ai/legal/privacy), [Cartesia DPA](https://cartesia.ai/legal), [Deepgram your data](https://developers.deepgram.com/trust-security/your-data), [Deepgram MIP opt-out](https://developers.deepgram.com/docs/the-deepgram-model-improvement-partnership-program), [Deepgram regional endpoints](https://developers.deepgram.com/reference/regional-endpoints)
- IRCTC own page: [internet ticketing](https://www.irctc.com/internet-ticketing.php). App guide copies: [Android](https://www.scribd.com/document/523334400/UserGuideIRCTC), [iOS](https://www.scribd.com/document/807449941/UserGuideIRCTCiOS). Flow guides: [FabHotels](https://fabhotels.com/blog/indian-railways/irctc), [Railrecipe on auto-upgradation](https://www.railrecipe.com/blog/irctc-auto-upgradation-of-railway-tickets/)
- Accessibility: [WCAG 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html), [WCAG 2.5.5](https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html)
- Problem statistics (deck slide 2): [UNFPA India Ageing Report 2023](https://india.unfpa.org/en/news/india-ageing-elderly-make-20-population-2050-unfpa-report), [ThePrint on NSS CMS:T 2025](https://theprint.in/opinion/from-aadhaar-to-upi-how-indias-digital-rails-can-include-not-exclude-older-adults/3053392/), [HelpAge India 2025 via Outlook Money](https://www.outlookmoney.com/news/digital-divide-among-elderly-66-find-digital-tools-too-confusing)
