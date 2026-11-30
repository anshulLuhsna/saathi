# Saathi script: every line, both languages

This is the source of truth for three things. `flow.js` reads its step table from it, the pre-recorded clips are rendered from it, and the demo video follows it.

Saathi speaks as a woman here ("सुन रही हूँ", "थांबते") to match the mockups. If you choose a male voice, change the verb endings marked ♀.

Slots in `{braces}` are filled at runtime. The scripted demo uses the sample values in the last column.

## 1. Data shape

```ts
type Lang = 'hi' | 'mr';
type Line = Record<Lang, string>;
type Step = {
  id: StepId;
  screen: 'start' | 'search' | 'results' | 'login' | 'passenger' | 'review' | 'payment';
  say: Line;                    // spoken + shown as caption
  target?: string;              // what gets the spotlight
  expects: 'trip' | 'yesno' | 'choice' | 'type' | 'tap' | 'none';   // 'type' = she fills the field herself; Saathi never writes into the app
  choices?: Record<string, Record<Lang, string[]>>;  // closed set, matched before NLU
  confirm?: Line;               // read-back for costly values
  sensitive?: true;             // mic hard-muted
  critical?: 'payment' | 'otp' | 'password' | 'confirm_booking';
};
```

## 2. Happy path

**Core principle: Saathi never fills a form.** Voice is only for her goal, yes / no and the global intents. Every field is filled by her: Saathi rings it, says what to type or pick, waits, and may read back what she typed (Claude.md S1). The old "tell me the name / age / gender" clips were removed on 30 Nov.

| # | id | Screen and target | हिंदी | मराठी | Expects | Demo value |
|---|---|---|---|---|---|---|
| 0 | `lang` | start | हिंदी या मराठी? नीचे दबाइए, या बोलिए। | हिंदी की मराठी? खाली दाबा, किंवा बोला. | choice: hi / mr | मराठी or हिंदी |
| 1 | `welcome` | search | नमस्ते! मैं साथी हूँ। आपको कहाँ जाना है? ऐसे बोलिए: "पुणे से मुंबई, कल।" | नमस्कार! मी साथी. तुम्हाला कुठे जायचंय? असं सांगा: "पुणे ते मुंबई, उद्या." | trip | "पुणे से मुंबई कल की टिकट चाहिए" |
| 2 | `trip_confirm` | search (fields still empty: this confirms her goal, nothing is filled) | {from} से {to}, {day} {date}। सही है? | {from} ते {to}, {day} {date}. बरोबर आहे का? | yesno | पुणे, मुंबई, कल, 30 नवंबर |
| 2b | `from` | search: From | "From" वाले डिब्बे को दबाइए। "पुणे" लिखिए, और नीचे से स्टेशन चुनिए। | "From" चा डबा दाबा. "पुणे" लिहा, आणि खालून स्टेशन निवडा. | type (she types, picks suggestion) | PUNE JN. |
| 2c | `to` | search: To | अब "To" वाले डिब्बे को दबाइए। "मुंबई" लिखिए, और नीचे से स्टेशन चुनिए। | आता "To" चा डबा दाबा. "मुंबई" लिहा, आणि खालून स्टेशन निवडा. | type | CSMT |
| 2d | `date` | search: Date | अब तारीख वाले डिब्बे को दबाइए, और 30 चुनिए। | आता तारखेचा डबा दाबा, आणि 30 निवडा. | type (she picks in the calendar) | 30 Nov |
| 3 | `search` | search: Search Trains | अब नीचे नारंगी "Search Trains" बटन दबाइए। | आता खालचं नारंगी "Search Trains" बटण दाबा. | tap | |
| 4 | `results` | results: first train card | {n} गाड़ियाँ मिलीं। सबसे पहली {train}, सुबह {dep} बजे चलती है, {arr} बजे मुंबई पहुँचती है। AC चेयर कार में सीट खाली है, {fare} रुपये। यही लें? | {n} गाड्या मिळाल्या. पहिली {train}, सकाळी {dep} ला सुटते, {arr} ला मुंबईला पोहोचते. AC चेअर कारमध्ये जागा आहे, {fare} रुपये. हीच घ्यायची का? | choice: yes / next / cheaper / evening | 3, डेक्कन क्वीन, 7:15, 10:25, 285 |
| 5 | `pick_class` | results: CC chip on that train | ठीक है। हरे निशान वाले इस डिब्बे को दबाइए। | ठीक आहे. हिरव्या खुणेचा हा डबा दाबा. | tap | |
| 6 | `login` ⚠ sensitive | login: username field | अब अपने खाते में जाना है। यूज़रनेम और पासवर्ड आप ख़ुद टाइप कीजिए। तब तक मैं माइक बंद रख रही हूँ♀। हो जाए तो "हो गया" दबाइए। | आता तुमच्या खात्यात जायचंय. युजरनेम आणि पासवर्ड तुम्ही स्वतः टाइप करा. तोपर्यंत मी माइक बंद ठेवते♀. झालं की "झालं" दाबा. | tap | |
| 7 | `name` | passenger: Name | "Name" वाले डिब्बे को दबाइए, और यात्री का पूरा नाम लिखिए। | "Name" चा डबा दाबा, आणि प्रवाशाचं पूर्ण नाव लिहा. | type (she types) | Shanta Kulkarni |
| 7b | `name_check` | passenger: Name | आपने लिखा: {name}। सही है? | तुम्ही लिहिलं: {name}. बरोबर आहे का? | yesno; no → `r15_fix_name` | |
| 8 | `age` | passenger: Age | अब "Age" वाले डिब्बे में उम्र लिखिए। | आता "Age" च्या डब्यात वय लिहा. | type (she types) | 67 |
| 9 | `gender` | passenger: Gender | अब "Gender" वाले डिब्बे को दबाइए। महिला के लिए "Female" चुनिए, पुरुष के लिए "Male"। | आता "Gender" चा डबा दाबा. महिलेसाठी "Female" निवडा, पुरुषासाठी "Male". | type (she picks) | Female |
| 10 | `seat` | passenger: Preference | अब "Seat Preference" दबाइए। खिड़की चाहिए, तो "Window" चुनिए। | आता "Seat Preference" दाबा. खिडकी हवी असेल, तर "Window" निवडा. | type (she picks); not Window → skip 10b | Window |
| 10b | `seat_note` | passenger: Preference | खिड़की वाली सीट माँग लेंगे, पर ये पक्का नहीं होता। ठीक है? | खिडकीजवळची जागा मागू, पण ती नक्की मिळेलच असं नाही. चालेल? | yesno; no → back to 10, she changes it | "हाँ, ठीक है" |
| 11 | `insurance` | passenger: Insurance | अब "Travel Insurance" दबाइए। बीमा 45 पैसे का है। लेना हो तो "Yes" चुनिए, नहीं तो "No"। | आता "Travel Insurance" दाबा. विमा 45 पैशांचा आहे. घ्यायचा असेल तर "Yes" निवडा, नाहीतर "No". | type (she picks) | Yes |
| 11b | `confirm_only` | passenger: "Book only if confirmed berths" | एक बात और। पक्की सीट न मिले तो टिकट न बने, ऐसा चाहिए? तो नीचे वाले छोटे चौकोर को दबाइए। | अजून एक गोष्ट. पक्की जागा मिळाली नाही तर तिकीट बनू नये, असं हवंय? तर खालचा छोटा चौकोन दाबा. | type (she ticks it), never pre-ticked; card button "नहीं चाहिए" skips | ticked |
| 12 | `continue` | passenger: Continue | सब भर गया। अब "Continue" दबाइए। | सगळं भरलं. आता "Continue" दाबा. | tap | |
| 13 | `review` | review: summary card | एक बार सुन लीजिए। {from} से {to}, {date}, {train}, AC चेयर कार, {name}, उम्र {age}। किराया {fare} रुपये। सब सही है? | एकदा ऐका. {from} ते {to}, {date}, {train}, AC चेअर कार, {name}, वय {age}. भाडं {fare} रुपये. सगळं बरोबर आहे का? | yesno | |
| 14 | `captcha` ⚠ sensitive | review: captcha box | तस्वीर में लिखे अक्षर आप ख़ुद भरिए। फिर "Continue" दबाइए। | चित्रातली अक्षरं तुम्ही स्वतः भरा. मग "Continue" दाबा. | tap | |
| 15 | `payment` ⛔ critical | payment: whole screen | यहाँ से पैसे का काम है। मैं यहाँ रुक रही हूँ♀। {fare} रुपये का भुगतान आप ख़ुद, ध्यान से कीजिए। OTP या PIN किसी को मत बताइए, मुझे भी नहीं। चाहें तो पहले {contact} को दिखा दीजिए। | इथून पुढे पैशांचं काम आहे. मी इथे थांबते♀. {fare} रुपयांचं पेमेंट तुम्ही स्वतः, सावकाश करा. OTP किंवा PIN कुणालाही सांगू नका, मलाही नाही. हवं तर आधी {contact} ला दाखवा. | none | 285, बेटे / मुलाला |

## 3. Closed answer sets (matched before any NLU)

These are matched fuzzily, after lowercasing, stripping punctuation and mapping Devanagari and Latin spellings to one key. The probe showed a bare "हाँ" can come back as "Huh." or "हा". That's why those are in the yes set.

| Key | हिंदी / Hinglish | मराठी |
|---|---|---|
| yes | हाँ, हां, हा, haan, han, ha, huh, जी, जी हाँ, ठीक है, सही है, बिल्कुल, हाँ जी, ok, okay | हो, होय, हो हो, बरोबर, ठीक आहे, चालेल, हां, ho, hoy |
| no | नहीं, ना, नहीं जी, गलत, nahi, na | नाही, नको, चूक, nahi, nako |
| next | दूसरी, अगली, और दिखाओ, dusri | दुसरी, पुढची, अजून दाखवा |
| cheaper | सस्ती, कम वाली, sasti | स्वस्त, कमी वाली |
| evening | शाम, शाम वाली, रात | संध्याकाळ, रात्री |
| window | खिड़की, विंडो, window, हाँ खिड़की | खिडकी, विंडो |
| any | कोई भी, कुछ भी, चलेगा | कोणतीही, काहीही, चालेल |
| female | महिला, औरत, लेडीज़, female | महिला, बाई, स्त्री |
| male | पुरुष, आदमी, जेंट्स, male | पुरुष, माणूस |

**Dates.** हिंदी आज / कल / परसों, Marathi आज / उद्या / परवा, plus "{n} तारीख", plus weekday names. "कल" always means tomorrow in this flow. Saathi reads the resolved date back, so a wrong guess gets caught at step 2.

**Cities.** Pune: पुणे, पूना, पुना, poona, pune, Pune Jn. Mumbai CSMT: मुंबई, बंबई, बम्बई, बॉम्बे, bombay, CSMT, VT. Dadar (DR): दादर, दादरला, dadar. Thane: ask which station. The probe turned "पुणे" into "पूना", so this table is required, not optional.

**Numbers.** She types her age herself, so number words are no longer parsed for field values. They are still converted to digits to spot a spoken PIN or OTP and redact it (rule 8).

**Normalisation before matching.** These rules come from real STT output in [golden-utterances.json](golden-utterances.json).

1. Strip punctuation and lowercase Latin text.
2. Match city and date words in **both scripts**. Ink returned "Pune से Mumbai" for one clip and "पुणे से मुंबई" for another. Add "बम्बई" alongside "बंबई".
3. Treat **ळ, ड़ and ल** as one letter in Marathi. "हळू" came back as "हड़ू".
4. Accept **digits for numbers**, and ignore words in other Indic scripts. "सदुसष्ट वर्षं" came back as "67 વર્ષ", with the second word in Gujarati script.
5. Match **Latin spellings of commands**. "थांबा" came back as "Thumba", so the stop set includes thamba, thumba, thamb, ruko, rukko and stop. Voice stop is still best-effort. The on-screen रुको / थांबा button is always visible and is the real guarantee.
6. Allow one-letter slips in stems: "तारिक" for "तारीख", "सांग" for "सांगा".
7. Fold **Gurmukhi and Gujarati** letters onto Devanagari by Unicode offset. "दुसरी गाडी दाखवा" came back as "ਦੂਸਰੀ ਗਾੜੀ ਦਾਖਵਾ".
8. Convert **number words** to digits before reading ages, dates and secrets. "Sixty-seven" becomes 67, "तीन दिसंबर" becomes 12-03, and "चार पाँच आठ दो" becomes 4582. Redaction depends on this step.
9. Add **Dadar** (दादर, दादरला) as its own station, with code DR. An unknown destination must leave `to` empty and ask, never crash. The first matcher crashed on it.

## 4. Global intents (work on every step)

| Intent | हिंदी triggers | मराठी triggers | Saathi does |
|---|---|---|---|
| repeat | फिर से, दोबारा, क्या बोला, फिर बोलो | पुन्हा, परत सांगा, काय म्हणालात | Replays the cached last clip. No new TTS. |
| slower | धीरे बोलो, आराम से | हळू बोला, हड़ू बोला, सावकाश | Pace 0.85 → 0.75, then replays. |
| stop | रुको, रुकिए, बस, ठहरो, ruko, stop | थांबा, बस, थांब, thamba, thumba | Stops audio and closes the mic. Says "ठीक है, मैं रुकी हूँ♀। जब चाहें माइक दबाइए।" / "ठीक आहे, मी थांबले♀. हवं तेव्हा माइक दाबा." |
| back | पीछे, वापस, गलती हो गई | मागे, परत जा, चूक झाली | Goes back one step, never past a completed critical step. |
| help | समझ नहीं आया, मदद, क्या करूँ | कळलं नाही, मदत, काय करू | Says the step's line in simpler words and spotlights the target again. |
| switch lang | मराठी में बोलो | हिंदीत बोला | Switches language and replays the step (if open question 7 says yes). |

## 5. Recovery lines

| Situation | हिंदी | मराठी |
|---|---|---|
| Didn't catch, 1st time | माफ़ कीजिए, मैं ठीक से सुन नहीं पाई♀। {step question} | माफ करा, मला नीट ऐकू आलं नाही. {step question} |
| Didn't catch, 2nd time | कोई बात नहीं। नीचे से चुन लीजिए, या फिर से बोलिए। | काही हरकत नाही. खालून निवडा, किंवा पुन्हा बोला. |
| Silence 8 s | मैं सुन रही हूँ♀। आराम से बोलिए। | मी ऐकते आहे♀. सावकाश बोला. |
| Silence 16 s | मैं माइक बंद कर रही हूँ♀। जब चाहें, माइक वाला बटन दबाइए। | मी माइक बंद करते♀. हवं तेव्हा माइकचं बटण दाबा. |
| User says a number on a sensitive step | रुकिए, ये नंबर मुझे मत बताइए। इसे आप ख़ुद टाइप कीजिए। | थांबा, हा नंबर मला सांगू नका. तो तुम्ही स्वतः टाइप करा. |
| No train matches | इस दिन सीट नहीं मिली। परसों की देखूँ? | या दिवशी जागा नाही. परवाची पाहू का? |
| Delete my data done | आपकी सारी बातें मिटा दी गईं। | तुमचं सगळं बोलणं पुसून टाकलं. |
| No key, first run | आवाज़ वाली चाबी नहीं लगी है, फिर भी मैं डेमो चला सकती हूँ♀। "डेमो चलाएँ" दबाइए। | आवाजाची चावी लावलेली नाही, तरीही मी डेमो चालवू शकते♀. "डेमो चालवा" दाबा. |

**Added for the live prototype (30 Nov).** Rendered by [tools/render_extra_clips.py](tools/render_extra_clips.py); the same text is in `CLIP{}` in [prototype-live.html](prototype-live.html). Change all three together.

| Clip | Situation | हिंदी | मराठी |
|---|---|---|---|
| `r1_sorry` | Didn't catch, 1st time (any voice step); the step's question clip plays right after | माफ़ कीजिए, मैं ठीक से सुन नहीं पाई♀। | माफ करा, मला नीट ऐकू आलं नाही. |
| `r5_trip_again` | Didn't catch the trip | कोई बात नहीं। फिर से बोलिए, जैसे: "पुणे से मुंबई, कल।" | काही हरकत नाही. पुन्हा सांगा, जसं: "पुणे ते मुंबई, उद्या." |
| `r7_trip_redo` | "No" at trip read-back | ठीक है, फिर से बताइए। आपको कहाँ जाना है? | ठीक आहे, पुन्हा सांगा. तुम्हाला कुठे जायचंय? |
| `r14_fix_back` | "No" at review: she goes back herself | ठीक है। फ़ोन का पीछे वाला बटन दबाइए, और नाम ठीक कीजिए। | ठीक आहे. फोनचं मागचं बटण दाबा, आणि नाव दुरुस्त करा. |
| `r15_fix_name` | "No" at name read-back, or after ◁ from review | ठीक है। "Name" वाले डिब्बे को फिर से दबाइए, और सही नाम लिखिए। | ठीक आहे. "Name" चा डबा पुन्हा दाबा, आणि बरोबर नाव लिहा. |
| `r9_other_trains` | "No / दूसरी" at train pick | बाकी गाड़ियों में AC की सीट खाली नहीं है। यही लें? | बाकीच्या गाड्यांमध्ये AC ची जागा रिकामी नाही. हीच घ्यायची का? |
| `r10_silence8` | Silence 8 s | मैं सुन रही हूँ♀। आराम से बोलिए। | मी ऐकते आहे♀. सावकाश बोला. |
| `r11_silence16` | Silence 16 s, mic goes off | मैं माइक बंद कर रही हूँ♀। जब चाहें, माइक वाला बटन दबाइए। | मी माइक बंद करते♀. हवं तेव्हा माइकचं बटण दाबा. |
| `r12_back_blocked` | ◁ pressed on the payment step | यहाँ से पीछे नहीं जा सकते। आप पैसे न भरें, तो कोई पैसा नहीं कटेगा। | इथून मागे जाता येत नाही. तुम्ही पैसे भरले नाहीत, तर काहीही कापलं जाणार नाही. |
| `r13_wa_ready` | One-tap WhatsApp to the trusted person | राहुल के लिए मैसेज तैयार है। भेजने का बटन आप ख़ुद दबाइए। | राहुलसाठी मेसेज तयार आहे. पाठवायचं बटण तुम्ही स्वतः दाबा. |
| `16_guide_upi` | "कहाँ दबाना है, दिखाओ" at payment | UPI यहाँ है, बस इसे दबाइए। PIN आप ख़ुद डालिए। मैं सिर्फ़ दिखा रही हूँ♀, सुन नहीं रही♀। | UPI इथे आहे, फक्त हे दाबा. PIN तुम्ही स्वतः टाका. मी फक्त दाखवतेय♀, ऐकत नाहीये. |

## 6. Rules the script follows

- **One instruction per line.** Each line names exactly one thing to do, in this shape: the action, then the colour or shape of the target, then the button's own English label in quotes, because the real screen shows English.
- **Numbers as words for TTS, digits on screen.** The renderer turns "7:15" into "सात बजकर पंद्रह मिनट" for Hindi before calling TTS. The caption keeps "7:15".
- **Questions invite longer answers.** "सही है?" invites "हाँ, सही है", which transcribes better than a bare "हाँ".
- **Never fill for her.** No line asks her to say a field value so Saathi can enter it. Every form line is "tap X, then type / pick Y".
- **Never ask for a secret.** No line asks the user to say a password, OTP, PIN, Aadhaar or card number. Sensitive steps tell them to type it and announce that the mic is off.
- **Name the stop clearly.** The payment line says that Saathi is stopping, why, what to do next, and who else could look.

## 7. Rendered clips (measured)

The happy path is rendered in [audio/](audio/), with a listen page at [audio/index.html](audio/index.html). It uses Cartesia Sonic 3.6 at speed 0.85, the Sneha voice for Hindi and Tanvi for Marathi. That's 16 clips per language: 83 s of Hindi and 86 s of Marathi, 1.4 MB in total.

Three lines are too long for an elder to hold in mind. The Hindi lengths are `04_results` 13.7 s, `15_payment_stop` 12.9 s and `13_review` 11.3 s. Split each into two turns before the real render:

- **results:** "तीन गाड़ियाँ मिलीं।" then, after a pause, the recommendation.
- **payment stop:** first the stop and the reason, then the OTP warning and the family option.
- **review:** first the journey, then the passenger and fare.

Keep every instruction line under about 6 s. Every line except those three already is.

**Done.** The split versions are rendered as `04a_results_count` (1.5 s) and `04b_results_pick` (7.4 s, no fare and no arrival, because both stay on screen), and `15a_payment_stop` (6.0 s) and `15b_payment_otp` (5.3 s). Recovery clips `r1` to `r4` exist in both languages. The review line is still single and runs 11.3 s. Split it during the build.

## 8. Pronunciation check of rendered clips (29 Nov)

Eight clips went back through Cartesia `ink-whisper` (batch, because the clips are MP3).

- **Hindi (03_search, 04b_results_pick, 06_login, 12_continue, 15b_payment_otp):** transcripts match the script. English words inside Hindi come through: "सर्च ट्रेंज बटन", "continue", "OTP या PIN", "यूजर नेम और पासवर्ड".
- **Marathi (03_search, 06_login, 15b_payment_otp):** the English terms come through, but the Marathi words came back garbled, for example "OTP कीमा पिन" for "OTP किंवा PIN". `ink-whisper` was already measured as poor on Marathi (section 4 of RECOMMENDATION.md), so this can't tell a TTS fault from an STT fault.
- **Follow-up:** WAV copies of the same three Marathi lines, streamed through `ink-preview`, came back word for word. Examples: "ओटीपी किंवा पिन कुणालाही सांगू नका मलाही नाही…", "…तोपर्यंत मी माईक बंद ठेवते. झालं की झालं दाबा." and "अजून एक प्रश्न पक्की जागा मिळाली नाही तर तिकीट बुकच करू नये का?" The earlier garbling was `ink-whisper`, not the voice.
- **Verdict:** no re-render needed in either language. A native Marathi listener should still judge the "konkani"-tagged accent (open question 3), but the words are intelligible to a machine.
