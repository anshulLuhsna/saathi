# Saathi demo video: "शांता जी की टिकट" (Shanta ji's ticket)

**Length:** 2:58 (the limit is 3:00) · **Upload:** YouTube, unlisted · **Subtitles:** English, burned in, for every spoken line
**Screens:** every app shot below names a file in [video-screens/](video-screens/). There are 35, numbered in film order. A silent animatic timed to this script is at [video-screens/animatic/saathi_animatic.mp4](video-screens/animatic/saathi_animatic.mp4). Rebuild both with `python3 design/video-screens/renderer/build.py`.

## What the judges must leave with

1. **The problem is real and specific.** A 70-year-old can't book a ticket alone. Help over the phone fails, and help from strangers puts her OTP at risk.
2. **Saathi gets to know her first:** big text, her language, her name, her son. After that it feels like *her* helper.
3. **Saathi guides; she taps.** It points with a purple ring and explains. It never taps, never listens to secrets, and stops before money moves.
4. **It copes with real life:** a soft voice, a whistling cooker, a missed answer.
5. **It runs:** one command and no API keys, in Hindi and Marathi.

## Characters

| Who | Details | Played by |
|---|---|---|
| **Shanta Kulkarni** | 70, widow, lives alone in a flat in Kothrud, Pune. Former school teacher. Reads Devanagari well and English slowly. Owns a budget Android phone that her son set up. | A real woman of about 70, with her written consent. A family member is ideal, because unrehearsed hesitation is the proof. |
| **Rahul Kulkarni** | Her son, 38, a software engineer in Bengaluru. He loves her but is always in meetings. Calls her आई. | Anyone of about 35–40. Two short shots. |
| **Sudha** | Shanta's elder sister in Dadar, Mumbai. Turns 75 on Monday 30 November. | Only a name on a calendar and a photo frame. |
| **Saathi** | Voice and card on the phone. Girl persona: young, warm, quick, never a son or daughter. Calls her शांता जी and always uses आप. | The app itself. Use the rendered Sneha voice at 0.85× speed. |
| **Narrator** | Calm English voice-over, used sparingly. | You. |

**Setting:** Sunday 29 November, about 10 am. Morning light, Shanta's dining table, a steel tumbler of chai, a pressure cooker on the stove behind her.

---

## Act 1 · The problem (0:00–0:32)

The judges have to *feel* the problem before they see a single screen. No app UI appears in this act.

### 1.1 · The calendar (0:00–0:05)
- **Shot:** close-up of a wall calendar. **30 Nov** is circled in red with "सुधा दीदी 75" in Shanta's handwriting. Slow pull back to Shanta at the table with her phone.
- **Sound:** clock ticking, a distant pressure cooker hiss.
- **VO:** "Tomorrow, Shanta ji's elder sister turns seventy-five, in Mumbai."

### 1.2 · The phone call that doesn't work (0:05–0:20)
- **Shot:** split screen. Left: Shanta, phone to her ear, squinting at a laptop showing a cluttered English booking site. Right: Rahul at a Bengaluru office desk, headset on, a meeting invite flashing.
- **Rahul:** "आई, ऊपर right side में हरा button है, वो दबाओ।"
- **Shanta:** "कौन सा हरा? यहाँ तो सब अंग्रेज़ी में है… छोटा-छोटा लिखा है।"
- **Rahul** (glancing at his meeting): "अच्छा रहने दो आई, मैं रात को कर दूँगा।"
- **Shanta** (quietly, after hanging up): "रात को भी भूल जाएगा।"
- **Subtitles:** "Mum, press the green button at the top right." · "Which green? It's all English… such tiny letters." · "Leave it, Mum, I'll do it tonight." · "He'll forget tonight too."
- **Judges see:** remote help fails because neither person can see the other's screen, and she ends up waiting.

### 1.3 · The risky shortcut (0:20–0:28)
- **Shot:** a mobile shop counter. A young shop assistant holds out his hand for her phone.
- **Shop assistant:** "आंटी, फ़ोन दीजिए, मैं कर देता हूँ। बस जो OTP आए, वो बता दीजिएगा।"
- **Shanta** hesitates and pulls the phone back to her chest.
- **On-screen text:** "Handing over the phone, password and OTP is how many scams start."
- **Judges see:** today's only alternative is handing over control.

### 1.4 · The turn (0:28–0:32)
- **On-screen text, white on black:** "~60 million Indians over 60 have a smartphone. Apps aren't built for them." *(Source: India Ageing Report 2023 and the NSS telecom survey 2025, as cited in Overview.md.)*
- **VO:** "What if her phone itself could explain, patiently, in her language, without ever taking control?"

### Title (0:32–0:36)
**Saathi** · *a voice guide for India's elders* · soft tanpura sting

---

## Act 2 · Onboarding: "आपको जान लें" (0:36–1:16)

Saathi learns who she is in about 40 seconds of film (about 3 minutes in real life). Use jump cuts. Lines marked **full** play with sound; the rest play under music with captions only.

| Time | Screen | Shanta does | Saathi says | Subtitle | What judges see |
|---|---|---|---|---|---|
| 0:36 | `01_ob_text_size_before` → `02_ob_text_size_after` | Holds the phone at arm's length, squints, taps **अ+**. "नमस्ते" grows. She smiles and taps the green **ठीक है**. | *(silent)* | *Step one: text she can actually read.* | Accessibility comes before any question. This screen needs no reading at all. |
| 0:39 | `03_ob_language_ask` | Taps **हिंदी**. | "अपनी भाषा चुनिए।" | Choose your language. | Her language, written in its own script. |
| 0:41 | `04_ob_language_confirm` | "हाँ।" | "नमस्ते! हिंदी ठीक है?" | Hello! Is Hindi right? · Yes. | Every answer is confirmed. |
| 0:43 | `05_ob_volume_ask` → `06_ob_volume_ring` | Leans in: "थोड़ा धीमा है…" | **Full:** "क्या मेरी आवाज़ साफ़ सुनाई दे रही है?" … "यहाँ दबाइए।" | Can you hear me clearly? · It's a bit soft… · Press here. | The first appearance of the **purple ring**, Saathi's one way of pointing. |
| 0:47 | `07_ob_volume_louder` | Taps **आवाज़ ज़्यादा** twice. The level bars rise. She nods. | *(a short sample line, louder)* | | She fixed it herself. |
| 0:49 | `08_ob_trust_promise1` | Listens, hand on chest. | **Full:** "नमस्ते! मैं साथी हूँ, फ़ोन में चलने वाली एक मशीन।" "हर बटन आपके हाथ से ही दबेगा। मैं सिर्फ़ बताऊँगी।" | I'm Saathi, a machine that runs in your phone. Every button is pressed by your own hand. I only explain. | Saathi says it's a machine, not a person, and that it guides but never drives. |
| 0:55 | `09_ob_trust_promise3` | Taps **आगे चलें**. | **Full:** "मैं कभी OTP या PIN नहीं माँगूँगी। कोई भी माँगे, मत बताइए।" | I'll never ask for an OTP or PIN. If anyone asks, don't tell them. | **Callback to 1.3:** the shop assistant asked for exactly this. |
| 0:59 | `10_ob_name_listening` | "शांता कुलकर्णी।" | "आपका नाम क्या है?" | What's your name? | Voice first. No typing. |
| 1:02 | `11_ob_name_readback` | "हाँ, सही है।" | "आपका नाम शांता है? सही लिखा है?" | Is it spelt right? | It reads her answer back to her. |
| 1:04 | `12_ob_address` | Small, pleased smile: "हाँ।" | **Full:** "मैं आपको शांता जी बुलाऊँ?" | Shall I call you Shanta ji? | Respect: Saathi doesn't pretend to be her child. |
| 1:07 | `13_ob_speech_form_ask` → `14_ob_speech_form` | Taps **"आप आ गईं"**. | "मैं आपसे कैसे बात करूँ?" | How should I speak to you? | Hindi verbs change with gender, so Saathi asks how she likes to be addressed. |
| 1:09 | `15_ob_age_listening` → `16_ob_age` | "सत्तर।" The **70–79** chip lights up. She taps the green button. | "आपकी उम्र कितनी है?" | How old are you? · Seventy. | She says the number and taps a big button. Her age is never spoken aloud again. |
| 1:11 | `17_ob_helpers_ask` → `18_ob_helpers` → `19_ob_helper_name_listening` → `20_ob_helper_name` | Taps **बेटा**, then: "राहुल।" | "…तो आप किसे बुलाती हैं?" · "बेटे का नाम राहुल। सही है?" | Whom do you call for help? · Rahul. | Saathi learns who her trusted person is. That pays off at the payment step. |
| 1:14 | `21_ob_done` | Laughs softly. | **Full:** "बहुत बढ़िया, शांता जी! आप तो पूरी तैयार हो गईं।" | Well done, Shanta ji! You're all set. | Warm, personal praise using her name. |

---

## Act 3 · Booking the ticket (1:16–2:36)

Cut between the screen recording (left two-thirds of the frame) and a camera on Shanta's face and hands (right third). The judges must see **her finger** make every tap.

### 3.1 · She says it in her own words (1:16–1:30)

**`22_bk_listening_home`** · Phone home screen. She taps Saathi and the card rises with the green **मैं सुन रही हूँ** pill and the wave.
- **Saathi:** "जी शांता जी, बोलिए! मैं सुन रही हूँ। आराम से, कोई जल्दी नहीं।"
- **Shanta:** "कल सुधा दीदी के घर मुंबई जाना है। पुणे से मुंबई की टिकट चाहिए।"
- **Subtitles:** "Go ahead, Shanta ji, I'm listening. No hurry." · "Tomorrow I'm going to Sudha didi's in Mumbai. I need a Pune to Mumbai ticket."

**`23_bk_confirm_trip`** · The rail app's search form, already filled in. Yes / no buttons on the card.
- **Saathi:** "ठीक है शांता जी! तो कल, सोमवार 30 नवंबर, पुणे से मुंबई की ट्रेन टिकट। सही है?"
- **Shanta:** "हाँ, सही है।" She taps the green **हाँ, सही है**.
- **Judges see:** no forms and no English. She speaks the way she'd talk to Rahul, and Saathi turns "कल" into a real date and checks it with her.

### 3.2 · Saathi points, she taps (1:30–1:48)

**`24_bk_search_ring`** · Purple ring and **यहाँ** tag on the orange **Search Trains** button.
- **Saathi:** "अब बैंगनी घेरे में, 'Search Trains' वाला बटन दबाइए।"
- **Shanta** taps it. *(Camera on her finger.)*

**`25_bk_results_ask`** · Train list, no ring yet. Yes / no on the card.
- **Saathi:** "तीन गाड़ियाँ मिलीं। सबसे पहली डेक्कन क्वीन, सुबह 7:15 बजे। यही लें?"
- **Shanta:** "हाँ, वही। डेक्कन क्वीन से तो हमेशा जाते थे।" *(Smiles at the memory.)*

**`26_bk_pick_class`** · Ring and tag on **AC Chair Car**, plus a short cheer.
- **Saathi:** "एकदम बढ़िया, शांता जी! अब बैंगनी घेरे वाले डिब्बे को दबाइए।" … "यह AC कुर्सी वाला डिब्बा है। 45 सीटें खाली हैं, ₹285। आराम से जाएँगी।"
- **Shanta's** finger hovers between two boxes, then taps the ringed one.
- **On-screen label (top corner):** **Saathi never taps. Shanta makes every tap.**
- **Subtitles:** "Now press the 'Search Trains' button in the purple ring." · "Three trains. The first is Deccan Queen at 7:15. Take this one?" · "Yes. We always took the Deccan Queen." · "Great, Shanta ji! Now press the box in the purple ring. AC chair car, 45 seats free, ₹285."
- **Judges see:** compare this with Rahul's "the green button at the top right" in 1.2. Saathi points at the exact button, on her screen, in her language.

### 3.3 · Password: Saathi stops listening (1:48–1:55)

**`27_bk_login_mic_off`** · Ring on **User Name**. The pill turns grey: **माइक बंद**.
- **Saathi:** "यूज़रनेम और पासवर्ड आप ख़ुद टाइप कीजिए। तब तक मैं माइक बंद रख रही हूँ।"
- **Shanta** types slowly with one finger, lips moving. Screen **`28_bk_login_filled`**: the fields are filled and the ring is gone. She taps the green **बस, हो गया**.
- **On-screen label:** **Mic off on secret fields. Nothing is heard or sent.**
- **Judges see:** the opposite of the shop assistant. Her secrets never leave her hands.

### 3.4 · The cooker whistles (1:55–2:13)

This is the one real mistake in the film. Leave it unpolished.

**`29_bk_seat_ask`** · Passenger form. She typed her own name and age (jump cut). Ring on **Seat Preference**.
- **Saathi:** "सीट कहाँ चाहिए, शांता जी: खिड़की के पास, रास्ते की तरफ़, या कोई भी चलेगी?"
- **Shanta** starts: "खिड़की…" and the **pressure cooker whistles** behind her and drowns her out. She laughs and looks back at the stove.

**`30_bk_seat_missed`**
- **Saathi:** "माफ़ कीजिए शांता जी, ठीक से सुनाई नहीं दिया। सीट कहाँ चाहिए…" … "बोलकर बताइए, या बैंगनी घेरे वाले डिब्बे को दबाकर ख़ुद चुनिए।"
- **Shanta,** clearly this time: "खिड़की वाली।" Then she taps the ringed field and picks **Window**.

**`31_bk_seat_done`** · Window filled in. Ring on **Continue**.
- **Saathi:** "एकदम बढ़िया, शांता जी! अब बैंगनी घेरे वाला 'Continue' बटन दबाइए।"
- **Subtitles:** "Where would you like to sit: window, aisle, or any?" · *(cooker whistle)* · "Sorry, Shanta ji, I didn't catch that." · "Window, please." · "Great! Now press 'Continue'."
- **Judges see:** a real Indian kitchen, a missed answer and a gentle recovery. Saathi apologises, repeats, offers a tap, and never blames her.

### 3.5 · Money: Saathi stops (2:13–2:29)

**`32_bk_payment_stop`** · Payment screen. The card turns caution amber; the pill shows **माइक बंद**.
- **Saathi:** "शांता जी, अब पैसे वाला हिस्सा आया। यह आप अपने हाथ से कीजिए।" … "मैं साथ हूँ, पर अब सुन नहीं रही। PIN और OTP सुरक्षित हैं।"
- **Hold** on the summary card for 2 seconds: ट्रेन टिकट · पुणे → मुंबई · सोमवार, 30 नवंबर · डेक्कन क्वीन 7:15 · 1 यात्री · खिड़की · **₹285**.

**`33_bk_payment_whatsapp`** · The card scrolled down: red scam warning and the WhatsApp button.
- **Saathi:** "मैं कभी PIN या OTP नहीं पूछूँगी। कोई भी पूछे, चाहे जानी-पहचानी आवाज़ में, मत बताइए।"
- **Shanta** taps **राहुल को WhatsApp करें**. *(The same Rahul she named during onboarding.)*
- **On-screen label:** **Saathi stops before money moves.**
- **Subtitles:** "Shanta ji, this is the money part. Do it with your own hands." · "I'm here, but not listening. Your PIN and OTP are safe." · "I'll never ask for your PIN or OTP. If anyone asks, even in a familiar voice, don't tell them."
- **Judges see:** a plain-language summary of what she's paying for, a scam warning that names the voice-clone trick, and her trusted person one tap away. She keeps control; family is informed, not handed the phone.

### 3.6 · Rahul finds out (2:29–2:36)

**`34_rahul_message`** · Rahul's phone in the Bengaluru office. The message from आई shows the ticket summary and ₹285, "Sent with Saathi". He grins and types "वाह आई! आपने ख़ुद कर लिया 👏".
- **Shot:** back to Shanta. She reads his reply, then looks into the camera.
- **Shanta:** "अब मैं ख़ुद कर लेती हूँ।"
- **Subtitle:** "Now I do it myself."
- **Judges see:** the same two people as in 1.2. The task took minutes, not days, and she did it herself.

---

## Act 4 · It's real, and it scales (2:36–2:52)

| Time | Shot | Audio |
|---|---|---|
| 2:36 | **`35_mr_pick_class`** beside `26_bk_pick_class`: the same step in Marathi ("आता जांभळ्या वर्तुळातला डबा दाबा.") and Hindi. | **VO:** "Hindi and Marathi today. The same card works on top of any app: trains now, then UPI, video calls and pensions, in more Indian languages." |
| 2:44 | Terminal: `docker compose up` with no `.env` file. Then the browser at `localhost:3000` shows the app. | **VO:** "It starts with one command and no API keys, falling back to recorded audio and a rule-based parser." |

## End card (2:52–2:58)

**Saathi** · *Guides, never pays.*
GitHub link · "Demo app. Not affiliated with IRCTC. No real booking or payment."

---

## Problem → how Saathi answers it, on screen

| Problem shown in Act 1 | Where the video answers it |
|---|---|
| Can't read tiny English text | 0a text size (`02`), Devanagari everywhere, big buttons |
| "The green button at the top right" over the phone | Purple ring and यहाँ tag on her own screen (`24`, `26`, `31`) |
| Waits days for Rahul | Booked in minutes; Rahul only gets a message (`34`) |
| Stranger asks for the OTP | Trust promise (`09`), mic off on passwords (`27`, `28`), stop at payment and scam warning (`32`, `33`) |
| Feels slow and ashamed | Patient "आराम से, कोई जल्दी नहीं", gentle recovery (`30`), praise by name (`21`, `26`) |

## Screen list (all 35, in film order)

| # | File | Based on |
|---|---|---|
| 01–02 | `ob_text_size_before` / `_after` | onboarding 0a |
| 03–04 | `ob_language_ask` / `_confirm` | onboarding 0b |
| 05 | `ob_volume_ask` | onboarding 0c, before her answer (**new**: no ring yet) |
| 06–07 | `ob_volume_ring` / `ob_volume_louder` | onboarding 0c (07 is **new**: bars raised, ring gone) |
| 08–09 | `ob_trust_promise1` / `_promise3` | onboarding 1 (09 is **new**: outline on promise 3) |
| 10–12 | `ob_name_listening`, `ob_name_readback`, `ob_address` | onboarding 2 |
| 13–14 | `ob_speech_form_ask` / `ob_speech_form` | onboarding 3 (13 is **new**: nothing chosen yet) |
| 15–16 | `ob_age_listening` / `ob_age` | onboarding 4, set to 70–79 (15 is **new**: listening) |
| 17–18 | `ob_helpers_ask` / `ob_helpers` | onboarding 5 (17 is **new**: nothing chosen yet) |
| 19–20 | `ob_helper_name_listening` / `ob_helper_name` | onboarding 5 (19 is **new**: listening) |
| 21 | `ob_done` | onboarding 6 close, with the practice call swapped for "आज क्या करना है?" |
| 22–23 | `bk_listening_home`, `bk_confirm_trip` | v2 screens 1–2 |
| 24 | `bk_search_ring` | **new:** ring on Search Trains |
| 25 | `bk_results_ask` | **new:** results with a yes / no question |
| 26 | `bk_pick_class` | v2 screen 3 |
| 27–28 | `bk_login_mic_off` / `bk_login_filled` | **new:** login, mic off (SCRIPT.md step 6), then filled in |
| 29 | `bk_seat_ask` | **new:** seat question, listening |
| 30 | `bk_seat_missed` | v2 screen 4 |
| 31 | `bk_seat_done` | **new:** Window filled, ring on Continue |
| 32–33 | `bk_payment_stop`, `bk_payment_whatsapp` | v2 screen 5 (33 is scrolled to the WhatsApp button) |
| 34 | `rahul_message` | **new:** Rahul's chat app (generic, no WhatsApp branding) |
| 35 | `mr_pick_class` | v2 screen 3, Marathi |

Every screen uses the girl persona, शांता जी as the form of address, and text size 1.25× in onboarding, matching the अ+ tap in the first shot.

The animatic (1920×1080, 2:58, silent) puts Act 1, the title, Act 4 and the end card on text cards, and shows each app screen for the time this script gives it, with the English subtitle beside it. Use it as the timing track in your editor and replace each card with the real footage.

## Production notes

- **Film only what the prototype really does.** The rules say "show your product working". The PNGs are for planning, the edit and the deck. If a screen isn't built in the prototype, cut its shot rather than show a mock-up as working. Check in particular onboarding, login (`22`), WhatsApp (`27`, `28`) and Marathi (`29`).
- **Two cameras.** Screen-record the phone frame in the browser, and film Shanta's face and hands on a phone camera. In Act 3, always show her finger landing on the ringed button.
- **Sound.** Use a clip-on mic on Shanta. Keep Saathi audible from the speaker so the room sound feels real. Record the cooker whistle for real.
- **Takes.** Do 3 takes of each voice beat. Keep a scripted safety take for each shot.
- **Pace.** Never speed up Saathi's voice. Cut the dead air between lines instead.
- **If you run long, cut in this order:** 1.4 statistic card → `06` (louder) → 3.3 login → Rahul's reply (keep Shanta's closing line).
- **No IRCTC logo** or name on screen, apart from the footer disclaimer.

## Decisions before filming

1. **Saathi's voice.** The script and screens use the girl persona, which matches the Sneha clips. The deck shots in `research/deck/shots/` still show the boy avatar. Pick one for both.
2. **Language.** The film is in Hindi, with Marathi in Act 4. If Shanta is more comfortable in Marathi, the whole film can switch, because every line exists in the mockups.
3. **The shop scene (1.3)** needs a second actor and a location. If that's hard, replace it with an on-screen text card over Shanta looking at an OTP SMS: "When nobody can help, people hand their phone, and their OTP, to strangers."
