# Saathi: build protocols for elders in India

Saathi is a voice guide that helps elders in India use phone apps, starting with train booking. Read [Overview.md](Overview.md) for the problem, the users and the impact. This file holds the rules every screen, flow, line of speech and feature must follow.

**Who we build for.** Indians in their 60s and 70s, in cities and small towns. Most use Android phones. Many have weak eyesight, mild hearing loss, shaky hands and little confidence on a phone. Many don't read English, and some read little at all. They are afraid of making a mistake, losing money or getting scammed. They speak Hindi, Marathi or English.

**The test for every decision.** Would a nervous 68-year-old in Pune, reading in Hindi on a cheap phone in sunlight with no one to help, feel this is easy, friendly and safe? If not, change it.

---

## How Claude must work in this project

1. **Always think about the audience.** When the user designs or describes a feature, review it against this file without being asked. Say what would confuse, strain or endanger an elder, and suggest the easier, friendlier or safer version. Don't just approve.
2. **Choose visual details for elders.** Pick every colour, font size, font weight, spacing and animation from the rules in Part 2, and say which rule it follows.
3. **Flag every conflict.** If a request breaks a rule here, say so before building, name the rule, and offer an alternative. Safety rules (S1–S8) are never traded for looks, speed or a smoother demo.
4. **Check before calling anything done.** Run the checklist in Part 3 on any UI or flow and report anything that fails.

---

## Part 1: Problems elders in India face with apps, by concern level

### Critical: money, safety and trust

| # | Problem | What it looks like |
|---|---|---|
| C1 | Scams and fraud | Fake "bank" or "KBC prize" calls, KYC-update SMS, links on WhatsApp, apps installed on a stranger's request (AnyDesk, screen sharing), fake UPI "collect" requests where they enter a PIN to *receive* money. |
| C2 | Sharing OTP, PIN and password | They read the OTP aloud to a caller or hand the phone to an agent or neighbour. They don't know an OTP is the same as a signature. |
| C3 | Paying or sending by accident | They tap "Pay" or "Send" without knowing it is final, pay twice because the screen was slow, or send to the wrong person. |
| C4 | Handing over the phone | They depend on children, neighbours or strangers, who then see private data, chats and bank apps. |
| C5 | Fear of breaking something | "If I press the wrong button, will my money go? Will the phone break?" So they stop trying. |
| C6 | Permission prompts | They "Allow" everything, or deny what they need, because the prompts are in English and sound technical. |

### High: can't finish the task

| # | Problem | What it looks like |
|---|---|---|
| H1 | English-only labels and jargon | "Submit", "Proceed", "Authenticate", "Captcha", "Quota", "Tatkal", "Berth preference", "Session expired". |
| H2 | Small text and low contrast | Grey text on white, thin fonts, text unreadable in sunlight. |
| H3 | Small tap targets | Tiny icons, links packed close together, the "x" on pop-ups. Shaky fingers hit the wrong one. |
| H4 | Too many steps and choices | IRCTC is a 12-screen maze with many fields per screen. They lose track of where they are. |
| H5 | Hidden controls | Hamburger menus, icons with no label, and actions you can only reach by swipe or long-press. |
| H6 | Layouts that move | An update moves the button they memorised, so they are lost again. |
| H7 | Error messages that blame or confuse | Red text, error codes, "Invalid input", with no idea what to fix. |
| H8 | Time limits | OTPs expire, sessions time out, Tatkal windows close. They panic and fail. |
| H9 | Forms and typing | Small keyboards, autocorrect, switching between Hindi and English keyboards, date pickers, dropdowns. |
| H10 | Captchas | Distorted text, "select all buses". Often impossible for them. |

### Medium: body, memory and confidence

| # | Problem | What it looks like |
|---|---|---|
| M1 | Weak eyesight | Presbyopia and cataracts. They need larger text and strong contrast, and get glare from bright white screens. |
| M2 | Hearing loss | Fast or high-pitched voices, a noisy home or street, and a cheap phone speaker. |
| M3 | Shaky hands and stiff fingers | Accidental taps, double taps, trouble with swipe, pinch and drag. |
| M4 | Memory and attention | They forget what they were doing after one interruption, and can't hold several instructions at once. |
| M5 | Low confidence and embarrassment | They feel slow, don't want to bother their children again, and give up quietly. |
| M6 | Low or no reading ability | Some read only their own script, slowly. Some don't read at all. |
| M7 | Different words for the same thing | "Station" vs "स्थानक", dates and numbers written in English, the 24-hour clock. |
| M8 | Pop-ups and ads | Rating requests, offers and fake "close" buttons that are really ads. |

### Lower: device and setting

| # | Problem | What it looks like |
|---|---|---|
| L1 | Cheap, old phones | 2–3 GB RAM, small storage, old Android, slow apps. |
| L2 | Weak network and data cost | Patchy 4G in small towns, small data packs. |
| L3 | Battery and settings confusion | Battery saver kills the app; volume, brightness or font size set wrong. |
| L4 | Too many notifications | Important alerts lost among spam. |
| L5 | Shared or second-hand phones | Accounts and apps left logged in by someone else. |

---

## Part 2: Protocols (must follow)

### 2.1 Safety (never broken)

- **S1. Guide, never drive.** Saathi never taps, types or submits for the user. It points, explains and waits. The user makes every tap.
- **S2. Hard stop at money and secrets.** Every step that touches payment, OTP, PIN, password, "send" or a final confirmation is marked `critical` in code. On a critical step, code forces Saathi to stop and explain, whatever the planner or LLM says.
- **S3. Mute on secret fields.** The mic turns off as soon as a password, OTP or PIN field is focused, and the screen shows it is off (a grey mic plus "Mic band hai", "mic is off"). That text never reaches logs, analytics or model requests.
- **S4. Saathi never asks for an OTP, PIN or password.** It says so during setup and repeats it before every critical step: "Saathi kabhi OTP nahi maangega. Koi bhi maange, mat batana." ("Saathi will never ask for your OTP. If anyone asks, don't tell them.")
- **S5. Warn about scams out loud.** Warn when you see UPI "collect" requests, unknown links, requests to install screen-sharing apps, prize or KYC messages, or anyone asking for an OTP. Use a calm, clear spoken warning plus a full-screen card. Never a small toast.
- **S6. Read back before anything final.** Before payment, read out the amount, the recipient or train, the date and the passengers, then ask "Sahi hai?" ("Is this right?"). Say amounts in words and digits: "₹1,250, ek hazaar do sau pachaas rupaye". Use Indian number grouping: ₹1,25,000.
- **S7. Keep the phone in their hand.** Never design a flow that needs a helper to hold or operate the phone. Family help, like "बेटे को दिखाएँ" ("show your son"), means sharing a summary, not giving control away.
- **S8. Privacy you can see.** Write no audio to disk. Keep transcripts in memory only, with a big "Mera data mitao" ("delete my data") button. A plain-language screen names every service that hears the voice.

### 2.2 Language and voice

- **V1. The user's language comes first.** All text and speech is in Hindi or Marathi, chosen once with big buttons on the first screen, each written in its own script: "हिंदी", "मराठी", "English". Never mix in English words when a common local word exists. If there is no common word (OTP, UPI), keep the term and explain it once.
- **V2. Speak slowly and simply.** Set the voice pace to about 0.8–0.9×. Use a warm, mid-pitch voice. Keep sentences to 12 words or fewer, and give one instruction per sentence.
- **V3. Ask one question at a time.** "Kahan jaana hai?" ("Where do you want to go?"), not "From, to and date batayein" ("tell me from, to and date").
- **V4. Confirm what you heard.** Repeat key values back ("Pune se Mumbai, kal 30 November. Sahi hai?") before moving on.
- **V5. The user can interrupt any time.** "ruko" (stop), "phir se bolo" (say it again), "dheere bolo" (slower), "peeche jao" (go back) and "madad" (help) always work, by voice and by visible buttons.
- **V6. Wait with patience.** Allow long pauses (at least 3–4 s of silence) before deciding the user has finished. Never cut an elder off mid-thought.
- **V7. Always offer a tap fallback.** Every voice question also shows large tap choices (chips for age, class, yes/no). After one failed hearing, show the chips. After two, say it more simply.
- **V8. Show captions always.** Show everything Saathi says as large on-screen text, in case of hearing loss or noise.
- **V9. Be respectful.** Always use "aap" (the respectful "you"). Never sound childish, never use "simple hai" ("it's simple") or "bas itna sa" ("it's only this"), and never blame. Reassure instead: "Koi baat nahi, phir se karte hain." ("No problem, let's try again.")
- **V10. Use local formats.** Dates like "30 नवंबर, शनिवार". 12-hour time with "subah", "dopahar" and "shaam" (morning, afternoon, evening). Say numbers in words when they matter.

### 2.3 Visual design: colour, type, layout

**Typography**

| Element | Size (CSS px on phone) | Weight | Line height |
|---|---|---|---|
| Body text, captions | **20px minimum** (22px for Devanagari) | 500 | 1.6–1.7 |
| Instruction ("what to do now") | 24–28px | 600 | 1.5 |
| Screen title | 26–30px | 700 | 1.4 |
| Button labels | 22–24px | 600–700 | — |
| Secondary or small text | **18px floor**, never smaller | 500 | 1.6 |

- **T1. Fonts.** Use fonts built for Devanagari: Noto Sans Devanagari, Mukta or Hind for Hindi and Marathi, and Noto Sans or Inter for English. Give every face a system fallback.
- **T2. No thin or light weights.** No weight below 400 anywhere, 500 for body text. No italics for meaning. NO LONG ALL-CAPS TEXT.
- **T3. Room for Devanagari.** Its vowel marks above and below the letters need the taller line height above. Never clip them.
- **T4. Respect the phone's settings.** Honour the system font scale up to 200% without breaking the layout. Use `rem`, not fixed px.

**Colour**

- **K1. Contrast.** Body text needs **at least 7:1** (WCAG AAA). Large text and button labels need **at least 4.5:1**. Never use grey-on-grey, light placeholder text or text over images.
- **K2. Background.** Use a soft warm off-white (for example `#FFFBF5`) with near-black text (`#1A1A1A`). Avoid pure white glare and pure black. Light mode is the default. An optional dark mode must keep the same contrast.
- **K3. Brand colours and their roles.** Red, green, yellow and grey are Saathi's brand colours. Their roles never change across the app:
  - **Green `#157A43` (white text): yes, confirm, safe, done.** Every "हाँ" / "हो" (Yes), "सही है" ("That's right") and success state.
  - **Red `#B42318` (white text): no, stop, danger, scam.** Every "नहीं" / "नाही" (No) button, the delete button and scam warnings. Because red covers both "No" and "danger", K4 tells them apart: a No button always carries ✗ and the word, and danger always carries ⚠ or ✋ with a spoken warning.
  - **Yellow `#F5B800` (near-black `#1A1A1A` text, never white): caution, check this.** Payment, PIN and OTP steps, no network, gentle notices, and the "मदद" / "मदत" (Help) button.
  - **Grey `#ECEEF2` with `#3F4654` text: neutral and off.** "Mic off", skipped or empty states, and other neutral labels. Grey text must still pass K1; never grey-on-grey.
  - **Primary action:** deep navy `#1F3A72` with white text, for the one "continue" button on a screen.
  - **Spotlight / "tap here":** Saathi's purple ring `#7C3AED`, a thick outline (4px or more) with a slow pulse. It is never taken from the host app's colours.
- **K4. Never colour alone.** Every state also has an icon and a word (✓ "Ho gaya" / "Done", ⚠ "Dhyaan dein" / "Pay attention", ✋ "Ruko" / "Stop"). About 1 in 12 men are colour-blind to red and green.
- **K5. Calm palette.** No neon, gradients behind text, or busy patterns.

**Layout and interaction**

- **L1. Big targets.** Tap targets are **at least 56×56px** (48px absolute floor), with at least 12px between them. Primary buttons are full width and at least 64px tall.
- **L2. One thing per screen.** One main action per screen, one question per step. Put the primary button in the same place on every screen (bottom, thumb reach).
- **L3. Tap only.** No swipe, long-press, pinch, drag or double-tap for anything important.
- **L4. Nothing hidden.** No hamburger menus, icon-only buttons, hover states or controls that are off-screen by default. Every icon has a text label.
- **L5. No step counters.** Never show "Step 3 of 6", progress bars or progress dots; a count of what's left only adds pressure. Instead, when a user comes back after an interruption, Saathi recaps in one short spoken sentence what's already done and what comes next, so a user interrupted for 10 minutes can pick up again.
- **L6. Always a way back.** "Peeche" (back) and "Madad" (help) are always visible. Anything other than a payment can be undone.
- **L7. Steady layouts.** Keep the same layout patterns everywhere. Never move controls between versions without a reason.
- **L8. Gentle motion.** Keep transitions slow (300ms or more) and minimal. Respect `prefers-reduced-motion`. Nothing flashes, and nothing moves while the user is reading.
- **L9. No interruptions.** No pop-ups, rating prompts, ads, carousels or auto-advancing content.
- **L10. Forgive shaky hands.** Ignore repeat taps within about 600ms, and disable a button after it is tapped until the next screen loads. That prevents double payments and double submits.

### 2.4 Flows and errors

- **F1. No time pressure.** No countdowns the user must beat. If a timer is outside our control (OTP expiry, sessions), say so early and calmly, and offer "naya OTP mangwayein" ("get a new OTP") as a big button.
- **F2. Few, friendly fields.** Ask for as little as possible, with smart defaults. Let the user say values ("sadsath", 67) instead of typing them. Use large chips, not dropdowns or date pickers.
- **F3. Kind errors.** Say what happened and the one thing to do next, in plain words, by voice and text. No error codes, no red walls of text, no "invalid". Example: "Umar samajh nahi aayi. Neeche se chuniye." ("I didn't catch the age. Please pick it below.")
- **F4. Wrong-tap recovery.** If the user lands on an unexpected screen, Saathi notices, reassures ("Koi baat nahi" / "No problem") and guides them back.
- **F5. Explain jargon at the point of use.** Explain "Tatkal", "berth" or "quota" the first time they appear, in one short sentence.
- **F6. Celebrate progress.** Give warm confirmations as steps finish ("Bahut badhiya, ab agla kadam" / "Very good, now the next step"). This builds the confidence to try alone next time.
- **F7. Teach over time.** Repeat users should need fewer prompts. Offer to let them try a step themselves first.

### 2.5 Performance and device

- **D1. Cheap phones.** Must run smoothly on a 2–3 GB RAM Android phone over slow 4G. Keep bundles small, avoid heavy frameworks and preload audio for the next step.
- **D2. Work without the network.** When a voice service or the network fails, fall back to recorded audio and tap choices, and say so kindly. Never show a blank or frozen screen.
- **D3. Always show it's working.** Every wait over 1 second gets a spoken and visible status ("Train dhoondh raha hoon…" / "Looking for trains…"). Silence makes elders think it broke.
- **D4. Volume.** Ask the user to raise the volume on first use if it is low, and give a big "Awaaz badhaao" ("louder") control.

---

## Part 3: Checklist before any UI or flow ships

- [ ] Every critical step (pay, OTP, PIN, password, send, final submit) stops, explains, and is enforced in code. (S1–S2)
- [ ] The mic is muted and visibly off on secret fields; no secret text reaches logs or model requests. (S3)
- [ ] The final action has a full read-back with the amount in words. (S6)
- [ ] All text is in the chosen language, with no unexplained English jargon. (V1, F5)
- [ ] Body text is 20px or more (22px for Devanagari), weight 500 or more, and nothing is under 18px. (T)
- [ ] Contrast is 7:1 for body text and 4.5:1 for large text, checked with a tool, not by eye. (K1)
- [ ] No meaning is carried by colour alone. (K4)
- [ ] Tap targets are 56px or more with 12px gaps; primary buttons are full width and 64px tall. (L1)
- [ ] One action per screen; Back and Help are visible; no gestures needed. (L2–L6)
- [ ] Every voice step has a tap fallback and captions. (V7–V8)
- [ ] Errors are kind, plain and say the next step. (F3)
- [ ] No timers the user has to beat; double taps are blocked. (F1, L10)
- [ ] It works with no keys or network, using the fallbacks. (D2)
- [ ] The layout still works at 200% system font scale and 360px width. (T4)
- [ ] Imagine the 68-year-old in Pune doing it alone. Would she finish it, and would she feel safe?
