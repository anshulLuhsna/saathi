# Saathi onboarding: "Aapko jaan lein" (getting to know you)

The first-run flow. It sets up the screen, the language and the voice for each elder, earns their trust, and learns just enough about them to make Saathi feel personal. Every screen follows the rules in [Claude.md](Claude.md). Rule codes are shown in brackets.

Sample lines are in Hindi. Once the user picks a language, every line is spoken and shown in that language only (V1).

---

## 1. Goals

1. The elder can read and hear Saathi comfortably before anything else happens.
2. The elder feels safe and understands that Saathi will never take control or ask for secrets.
3. Saathi learns the elder's name, how to speak to them, their age range, and who helps them with phone tasks.
4. The flow ends with a first small win: a practice task using the helper's name.

**Target length:** about 3 minutes, with one question per screen.

## 2. Flow principles

| Principle | Rule |
|---|---|
| Voice first. Large tap chips are always on screen; the keyboard is used only to fix spelling. | V7, F2 |
| One question per screen, and the primary button is always at the bottom. | L2 |
| Every answer is read back and confirmed: "सही है?" ("Is this right?") | V4 |
| No step counter, progress bar or dots. On return, Saathi recaps in one spoken sentence. | L5 |
| "पीछे" (Back) and "मदद" (Help) are always visible. Every question after the name can be skipped. | L6 |
| No timers. Saathi waits at least 4 seconds of silence before deciding the user has finished. | F1, V6 |
| Captions show everything Saathi says. | V8 |
| Every answer is saved on the phone as it is given, and nothing is sent off it. | S8 |

## 3. Screen order

```
0a Text size  →  0b Language  →  0c Volume & speed  →  1 Trust
   →  2 Name  →  3 Speaking form  →  4 Age  →  5 Helper  →  6 Summary & first task
```

---

## 4. Screens

### 0a. Text size (silent)

Saathi does not speak yet. This screen needs no reading.

- **Screen:** a very large sample word, **नमस्ते** (Hello), with two big buttons, **A−** and **A+**, and a full-width green **✓** button.
- **Default:** the phone's current text size, but never below 22px (T4).
- **Behaviour:** each tap visibly resizes the sample. The choice applies to all of Saathi.
- **Saves:** `textScale`

### 0b. Language

- **Languages for now:** Hindi and Marathi only.
- **Default language:** Hindi. Marathi is selected instead when the first available signal points to it:
  1. a family invite link with Marathi chosen
  2. a Marathi keyboard installed or enabled
  3. the phone's language set to Marathi
  4. a SIM registered in the Maharashtra or Mumbai telecom circle

  No location permission is asked for (C6), and these signals never leave the phone (S8).
- **Saathi says, in the default language:** "अपनी भाषा चुनिए।" ("Choose your language.") In Marathi: "तुमची भाषा निवडा।"
- **Screen:** two very large buttons, stacked and full width. The default is selected and shown first:

  | |
  |---|
  | **हिंदी** |
  | **मराठी** |

  Both languages use Devanagari, so the word itself is the cue. Each button is 96px tall, and tapping one makes Saathi say its name aloud.
- **On tap:** Saathi greets the user in that language and confirms. In Hindi: "नमस्ते! हिंदी ठीक है?" ("Hello! Is Hindi right?") In Marathi: "नमस्कार! मराठी बरोबर आहे का?" ("Hello! Is Marathi right?") Chips appear in that language: **✓ हाँ / हो** ("Yes" in Hindi / Marathi) · **✗ नहीं / नाही** ("No").
- **Always on this screen:** a 🔊 **+ / −** volume button at the top, for an elder who can't hear the first prompt.
- **From here on:** Saathi speaks and shows only the chosen language.
- **Saves:** `language`

### 0c. Volume and voice speed

- **Saathi asks:** "क्या मेरी आवाज़ साफ़ सुनाई दे रही है?" ("Can you hear my voice clearly?") Chips: **हाँ** ("Yes") · **नहीं** ("No")
- **Screen:** two big buttons, **🔉 आवाज़ कम** ("quieter") and **🔊 आवाज़ ज़्यादा** ("louder"), each 72px tall.
- **If the answer is "No" or there is no answer:**
  - Saathi spotlights 🔊 with a thick pulsing outline and says "यहाँ दबाइए" ("Press here") (K3).
  - An arrow points to the phone's side volume key.
  - Each tap plays a short sample so the change can be heard.
- **Voice speed:** Saathi asks "क्या मैं सही रफ़्तार से बोल रहा हूँ?" ("Am I speaking at the right speed?") Chips: **ठीक है** ("It's fine") · **धीरे बोलो** ("Speak slower")
- **What Saathi changes:** only its own media volume, never another app's (S1).
- **Saves:** `volume`, `voiceRate` (default 0.85×, slower 0.75×)

### 1. Trust

This screen uses the calm brand colours: green for the shield and the promises, navy for the Continue button (K3). There is no yes/no answer here, so no red appears.

- **Hero:** a 120px **shield with a check mark** in deep green `#157A43`, on a soft green circle `#DFF3E7`.
- **Saathi says:** "नमस्ते! मैं साथी हूँ। मैं आपको फ़ोन चलाना सिखाऊँगा। आप हमेशा सुरक्षित रहेंगे।" ("Hello! I'm Saathi. I'll teach you to use your phone. You will always be safe.")
- **Three promise cards.** Saathi speaks them one at a time:

  | Icon | Promise | Colour |
  |---|---|---|
  | 🛡 Shield | "हर बटन आप खुद दबाएँगे। मैं सिर्फ़ बताऊँगा।" ("You press every button yourself. I only explain.") (S1) | Green `#157A43` |
  | 🔒 Lock | "आपकी बातें सिर्फ़ इसी फ़ोन में रहेंगी।" ("What you tell me stays only on this phone.") (S8) | Navy `#1F3A72` |
  | 🚫 OTP | "मैं कभी OTP या PIN नहीं माँगूँगा। कोई भी माँगे, मत बताना।" ("I will never ask for an OTP or PIN. If anyone asks, don't tell them.") (S4) | Navy `#1F3A72` |

- **Icons:** bundled SVG icons, not emoji, so they look the same on every phone.
- **Button:** **आगे चलें** ("Continue"), full width, blue.

### 2. Name (voice first)

- **Saathi asks:** "आपका नाम क्या है?" ("What is your name?")
- **Screen:** a 96px mic in the centre that starts listening on its own, with the caption "सुन रहा हूँ…" ("listening…").
- **Read-back:** the name is shown at 32px in the user's script.
  - Saathi asks: "आपका नाम **सुनीता** है? सही लिखा है?" ("Your name is Sunita? Is it spelt right?")
  - Chips: **✓ सही है** ("That's right") · **✏ ठीक करें** ("Fix it")
- **Fixing the spelling, easiest first:**
  1. **Tap a spelling:** 2–3 likely spellings from speech recognition, shown as chips (सुनीता · सुनिता · सुनीथा)
  2. **Say it again:** **🎤 फिर से बोलूँ** ("Let me say it again")
  3. **Keyboard, last:** opens with the name already filled in, the cursor at the end, in the chosen script. The user only fixes the wrong letter.
- **How to address them:** Saathi asks "मैं आपको सुनीता जी बुलाऊँ?" ("Shall I call you Sunita ji?") Chips: **हाँ** ("Yes") · **कुछ और बोलूँ** ("I'll say something else"), for titles like Aai, Dada or Nani.
- **Saves:** `name`, `addressAs`

### 3. How Saathi should speak to you

In Hindi and Marathi, Saathi's verbs change with the listener's gender, so this replaces a plain gender question.

- **Saathi asks:** "मैं आपसे कैसे बात करूँ?" ("How should I speak to you?")
- **Chips:**
  - 👩 **"आप आ गईं"** (the form used for a woman)
  - 👨 **"आप आ गए"** (the form used for a man)
  - **बताना नहीं** ("I'd rather not say")
- **Helper line:** "इससे मैं सही तरह से बोलूँगा।" ("This helps me speak to you correctly.")
- **If skipped:** Saathi uses gender-neutral sentences.
- **Saves:** `speechForm`: `f` | `m` | `neutral`

### 4. Age

- **Saathi asks:** "आपकी उम्र कितनी है?" ("How old are you?") It accepts a spoken number such as "सड़सठ" (sixty-seven) and maps it to a range.
- **Chips:** **50 से कम** ("under 50") · **50–59** · **60–69** · **70–79** · **80–89** · **90 या ज़्यादा** ("90 or more")
- **Read-back:** "60 से 69 साल। सही है?" ("60 to 69 years. Is that right?")
- **Used for:** how much Saathi explains, and a slower default voice for 80+. The choices from 0a and 0c always win, and Saathi never says the age aloud again.
- **Saves:** `ageBand`

### 5. Who helps you

- **Saathi asks:** "जब पैसे भेजने हों या फ़ोन में मदद चाहिए, तो आप किसे बुलाते हैं?" ("When you need to send money or need help with the phone, whom do you call?")
- **Picture chips, more than one allowed:** 👨 **बेटा** (son) · 👩 **बेटी** (daughter) · 👦 **पोता** (grandson) · 👧 **पोती** (granddaughter) · **और कोई** ("someone else")
- **For each chosen person, one screen each:**
  - **Name:** "आपके बेटे का नाम?" ("Your son's name?") Same voice-first and fix-spelling pattern as Screen 2.
  - **Nickname (optional):** "घर में उसे क्या बुलाते हैं?" ("What do you call him at home?") with a **छोड़ें** ("Skip") button.
- **Not asked here:** phone numbers, contacts or photos. These are asked for only when first needed, with their own explanation (C6).
- **Wording rule:** never suggest handing the phone to the helper. Help from family means sharing a summary, not giving control (S7).
- **Saves:** `helpers[]` as `{ relation, name, nickname? }`

### 6. Summary and first task

- **Recap card.** Each line is a big row that can be tapped to change it:
  - नाम (name): सुनीता जी
  - उम्र (age): 60–69
  - मदद (help): राहुल (बेटा, son), "बबलू" (Bablu)
- **Saathi says:** "सब सही है? यह सब सिर्फ़ आपके फ़ोन में है। कभी भी मिटा सकते हैं।" ("Is everything right? This is all only on your phone. You can delete it any time.") It then shows where **मेरा डेटा मिटाओ** ("delete my data") is (S8).
- **Button:** **✓ सब सही है** ("Everything is right"), green, full width.
- **Warm close (F6):** "बहुत बढ़िया, सुनीता जी! चलिए राहुल को वीडियो कॉल करना सीखें?" ("Very good, Sunita ji! Shall we learn to video call Rahul?")

---

## 5. How each answer personalizes Saathi

| Data | Used for |
|---|---|
| `textScale`, `volume`, `voiceRate` | Every screen and every spoken line |
| `language` | All speech, captions and buttons |
| `name`, `addressAs` | Greetings and encouragement, and the scam warning ("सुनीता जी, रुकिए!", "Sunita ji, stop!") |
| `speechForm` | Correct verb forms in every sentence |
| `ageBand` | How much Saathi explains, and the default voice speed |
| `helpers[]` | Natural goals ("बेटी को कॉल", "call my daughter"), home-screen quick actions, passenger suggestions when booking, and scam advice: "कोई अनजान पैसे माँगे, तो पहले राहुल से पूछिए।" ("If a stranger asks for money, ask Rahul first.") |

## 6. Data and privacy

- **Storage:** everything stays on the phone. No audio is ever written to disk.
- **Model requests:** names are replaced with placeholders (`{helper_1}`) before anything is sent to a model. They are filled back in on the phone.
- **Editing and deleting:** a labelled **"मेरे बारे में"** ("About me") button on the home screen opens every answer for editing (L4). **मेरा डेटा मिटाओ** ("delete my data") erases everything.

```ts
type Profile = {
  textScale: number;            // 1.0–2.0
  language: 'hi' | 'mr';
  volume: number;               // 0–1, Saathi's own media stream
  voiceRate: number;            // 0.75–0.9
  name: string;
  addressAs: string;            // "सुनीता जी", "आई"
  speechForm: 'f' | 'm' | 'neutral';
  ageBand?: '<50' | '50-59' | '60-69' | '70-79' | '80-89' | '90+';
  helpers: { relation: 'son' | 'daughter' | 'grandson' | 'granddaughter' | 'other';
             name: string; nickname?: string }[];
  onboardingDoneAt?: string;
};
```

## 7. Visual specs

| Element | Spec | Rule |
|---|---|---|
| Background / text | `#FFFBF5` / `#1A1A1A` | K2, K1 |
| Question text | 28px, weight 700, Noto Sans or the script's Noto face, line height 1.5 | T |
| Captions and helper lines | 22px, weight 500, line height 1.7 | T, T3 |
| Language buttons | full width, 96px tall, 32px weight 700, 2px dark border, selected one with a 4px blue outline and ✓ | L1, K4 |
| Answer chips | at least 64px tall, 2 per row, 12px gaps, 22px weight 600 | L1 |
| Primary button | full width, 64px tall, navy `#1F3A72` with white 24px weight 700 text, always at the bottom | K3, L2 |
| Confirm / Yes button | green `#157A43`, white text, with a ✓ icon and a word | K3, K4 |
| No button | red `#B42318`, white text, with a ✗ icon and a word | K3, K4 |
| Caution notice | yellow `#F5B800` edge on a soft yellow `#FFF4CC` background, near-black text | K3 |
| Neutral / off | grey `#ECEEF2` with `#3F4654` text | K3, K1 |
| Trust shield | 120px, `#157A43` on `#DFF3E7` | K3 |
| Spotlight | 4px high-visibility outline with a slow pulse; respects reduced motion | K3, L8 |
| Taps | repeat taps within 600ms are ignored; a button is disabled once tapped | L10 |
| Fonts | Noto Sans Devanagari or Mukta, bundled with system fallbacks | T1 |

## 8. Edge cases

| Case | What Saathi does |
|---|---|
| Name misheard twice | Says "कोई बात नहीं, नीचे से चुनिए या लिख दीजिए।" ("No problem, pick it below or type it.") and opens the spelling chips, then the keyboard (F3) |
| No helper, or the question is skipped | Says "ठीक है, बाद में जोड़ सकते हैं।" ("Okay, you can add someone later.") and goes to the summary |
| User leaves partway and comes back | Recaps in one sentence: "आपने नाम बता दिया है। अब उम्र।" ("You've told me your name. Now your age.") (L5) |
| No network | Plays recorded prompts and switches to taps only; tells the user kindly (D2) |
| Phone is set to a large system font | The layout still works at 200% scale and 360px width (T4) |

## 9. Checklist before shipping

- [ ] Every screen has captions and a tap fallback. (V7, V8)
- [ ] No step counter, progress bar or dots. (L5)
- [ ] Contrast checked with a tool: 7:1 for body text, 4.5:1 for large text. (K1)
- [ ] Every Hindi and Marathi line has been checked by a native speaker, and Devanagari vowel marks are never clipped. (V1, T3)
- [ ] No permission prompt anywhere in onboarding. (C6)
- [ ] Names never reach logs or model requests unmasked. (S8)
- [ ] Back and Help are visible on every screen. (L6)
- [ ] Colours follow the brand roles: green for yes, red for no and stop, yellow for caution, grey for neutral. Each also has an icon and a word. (K3, K4)
- [ ] A 68-year-old in Pune can finish it alone and feels safe.

## 10. Open items

- More Indian languages (Bengali, Telugu, Tamil, Gujarati, Kannada) can come later. Each needs its own speech recognition, voice and translation, and the language screen would then move to a grid of buttons, each written in its own script.
- `Claude.md` (V1) still lists English as a language. Decide whether English stays as an option.
