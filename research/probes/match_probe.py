import json, re, sys, unicodedata

CITIES = {
    "PUNE": ["pune", "poona", "puna", "पुणे", "पूना", "पुना", "पुण्याहून", "पुण्या"],
    "CSMT": ["mumbai", "bombay", "मुंबई", "मुंबईला", "बंबई", "बम्बई", "बॉम्बे", "csmt"],
    "DR": ["dadar", "दादर", "दादरला"],
}
DATES = {"+1": ["kal", "कल", "उद्या", "उद्याचं", "उद्याच"], "+2": ["parso", "परसों", "परवा"], "0": ["aaj", "आज"]}
MONTHS = {"12": ["दिसंबर", "डिसेंबर", "december", "dec"], "11": ["नवंबर", "नोव्हेंबर", "november", "nov"]}
YES = ["हाँ", "हां", "हा", "haan", "han", "ha", "huh", "जी", "सही", "ठीक", "हो", "होय", "बरोबर", "चालेल", "ok", "okay"]
NO = ["नहीं", "ना", "nahi", "गलत", "नाही", "नको", "चूक", "चुकली"]
INTENTS = {
    "repeat": ["फिर से", "दोबारा", "पुन्हा", "परत सांग", "phir se"],
    "slower": ["धीरे", "आराम से", "हळू", "सावकाश"],
    "stop": ["रुको", "रुकिए", "ठहरो", "थांब", "thamb", "thumb", "ruko", "rukko", "stop"],
}
CHOICES = {"next": ["दूसरी", "दुसरी", "अगली", "पुढची", "dusri", "next"], "cheaper": ["सस्ती", "स्वस्त", "sasti", "cheap"]}
WINDOW = ["खिड़की", "खिडकी", "window", "विंडो"]
AGES = {"सड़सठ": 67, "सदुसष्ट": 67}
FIX = {"date": ["तारीख", "तारिक", "तारी", "date"]}
DIGIT_WORDS = {
    "शून्य": 0, "zero": 0, "एक": 1, "one": 1, "दो": 2, "दोन": 2, "two": 2, "तीन": 3, "three": 3,
    "चार": 4, "four": 4, "पाँच": 5, "पांच": 5, "पाच": 5, "five": 5, "छह": 6, "छः": 6, "सहा": 6, "six": 6,
    "सात": 7, "seven": 7, "आठ": 8, "eight": 8, "नौ": 9, "नऊ": 9, "nine": 9,
}
TENS_EN = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90}
SECRET_CUES = ["otp", "ओटीपी", "pin", "पिन", "आधार", "aadhaar", "aadhar", "card", "कार्ड", "cvv", "password", "पासवर्ड"]


def fold_scripts(t):
    out = []
    for ch in t:
        o = ord(ch)
        if 0x0A00 <= o <= 0x0A7F:
            ch = chr(o - 0x100)
        elif 0x0A80 <= o <= 0x0AFF:
            ch = chr(o - 0x180)
        out.append(ch)
    return "".join(out)


def norm(t):
    t = fold_scripts(unicodedata.normalize("NFC", t)).lower()
    t = re.sub(r"[।.,!?…\"“”-]", " ", t)
    t = t.replace("ड़", "ळ").replace("ड़", "ळ")
    return " ".join(t.split())


def numberize(t):
    words = t.split()
    out, i = [], 0
    while i < len(words):
        w = words[i]
        if w in TENS_EN:
            n = TENS_EN[w]
            if i + 1 < len(words) and words[i + 1] in DIGIT_WORDS and DIGIT_WORDS[words[i + 1]] > 0:
                n += DIGIT_WORDS[words[i + 1]]
                i += 1
            out.append(str(n))
        elif w in DIGIT_WORDS:
            out.append(str(DIGIT_WORDS[w]))
        else:
            out.append(w)
        i += 1
    return " ".join(out)


def redact(text):
    t = numberize(norm(text))
    joined = re.sub(r"(?<=\d) (?=\d)", "", t)
    cue = any(c in t for c in SECRET_CUES)
    masked = re.sub(r"\d{12}", "[AADHAAR]", joined)
    masked = re.sub(r"\d{13,19}", "[CARD]", masked)
    if cue:
        masked = re.sub(r"\d{4,8}", "[SECRET]", masked)
    return masked, masked != joined


def has(t, words):
    return any(norm(w) in t for w in words)


def parse(text, step):
    _, hit = redact(text)
    if hit:
        return {"redact": True}
    t = norm(text)
    if not t:
        return {"answer": "unknown", "then": "show_chips"}
    for k, ws in INTENTS.items():
        if has(t, ws):
            return {"intent": k}
    if step == "welcome":
        out = {}
        hits = sorted((t.find(norm(w)), c) for c, ws in CITIES.items() for w in ws if norm(w) in t)
        cities = []
        for _, c in hits:
            if c not in cities:
                cities.append(c)
        src = next((c for c, ws in CITIES.items() for w in ws
                    if re.search(re.escape(norm(w)) + r"\s*(से|se)(?=\s|$)|" + re.escape(norm(w)) + r"हून", t)), None)
        if src:
            out["from"] = src
            rest = [c for c in cities if c != src]
            if rest:
                out["to"] = rest[0]
        elif len(cities) == 2:
            out["from"], out["to"] = cities
        nt = numberize(t)
        for mm, ws in MONTHS.items():
            for w in ws:
                m = re.search(r"(\d{1,2})\s*" + re.escape(norm(w)), nt)
                if m:
                    out["date"] = f"{mm}-{int(m.group(1)):02d}"
        if "date" not in out:
            for d, ws in DATES.items():
                if has(t, ws):
                    out["date"] = d
        return out
    if step == "age":
        nt = numberize(t)
        m = re.search(r"\d+", nt)
        if m:
            return {"age": int(m.group())}
        for w, n in AGES.items():
            if norm(w) in t:
                return {"age": n}
    if step == "seat" and has(t, WINDOW):
        return {"answer": "window"}
    for k, ws in CHOICES.items():
        if has(t, ws):
            return {"answer": k}
    if has(t, NO):
        r = {"answer": "no"}
        for k, ws in FIX.items():
            if has(t, ws):
                r["fix"] = k
        return r
    if has(t, YES):
        return {"answer": "yes"}
    return {"answer": "unknown", "then": "show_chips"}


cases = json.load(open(sys.argv[1], encoding="utf-8"))["cases"]
fails = 0
for c in cases:
    got = parse(c["heard"], c["step"])
    ok = got == c["expect"]
    fails += not ok
    print(("PASS" if ok else "FAIL"), c["lang"], c["step"], repr(c["heard"]), "->", got, "" if ok else f"(want {c['expect']})")
for c in cases:
    if c["expect"].get("redact"):
        print("  redacted:", redact(c["heard"])[0])
print(f"{len(cases) - fails}/{len(cases)} pass")
