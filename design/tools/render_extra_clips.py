#!/usr/bin/env python3
"""Renders the prototype's extra Saathi lines (recovery, redo, silence, payment guide) in the same voices as audio/.

  python3 tools/render_extra_clips.py           # renders missing clips only
  python3 tools/render_extra_clips.py --force   # re-renders all

Cartesia Sonic, Sneha (hi) / Tanvi (mr), speed 0.85, 24 kHz mono 64 kbps MP3, matching the happy-path clips.
Reads CARTESIA_API_KEY from the environment or .env at the repo root; the key is never printed.
Then run: python3 tools/clip_timing.py --inject prototype-live.html
The wording is mirrored in SCRIPT.md §5 and in CLIP{} inside prototype-live.html; change all three together.
"""
import json, os, subprocess, sys, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
AUDIO = os.path.join(os.path.dirname(HERE), 'audio')
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))   # repo root
VOICE = {'hi': '6b02ffe5-e3cb-48c0-a023-c72f85953375', 'mr': '6885d235-07d5-4003-babe-b55e03eb88a3'}

LINES = {
 # Core principle: Saathi never fills a field. These replace the old "tell me X" clips (07, 07b, 08, 09, 10, 11, 11b, r1_miss_age).
 # Text is what the voice reads: numbers spelled out; the caption in prototype-live.html keeps digits.
 '02b_from':        {'hi': '"From" वाले डिब्बे को दबाइए। "पुणे" लिखिए, और नीचे से स्टेशन चुनिए।', 'mr': '"From" चा डबा दाबा. "पुणे" लिहा, आणि खालून स्टेशन निवडा.'},
 '02c_to':          {'hi': 'अब "To" वाले डिब्बे को दबाइए। "मुंबई" लिखिए, और नीचे से स्टेशन चुनिए।', 'mr': 'आता "To" चा डबा दाबा. "मुंबई" लिहा, आणि खालून स्टेशन निवडा.'},
 '02d_date':        {'hi': 'अब तारीख वाले डिब्बे को दबाइए, और तीस चुनिए।', 'mr': 'आता तारखेचा डबा दाबा, आणि तीस निवडा.'},
 '07_name_type':    {'hi': '"Name" वाले डिब्बे को दबाइए, और यात्री का पूरा नाम लिखिए।', 'mr': '"Name" चा डबा दाबा, आणि प्रवाशाचं पूर्ण नाव लिहा.'},
 '07b_name_check':  {'hi': 'आपने लिखा: शांता कुलकर्णी। सही है?', 'mr': 'तुम्ही लिहिलं: शांता कुलकर्णी. बरोबर आहे का?'},
 '08_age_type':     {'hi': 'अब "Age" वाले डिब्बे में उम्र लिखिए।', 'mr': 'आता "Age" च्या डब्यात वय लिहा.'},
 '09_gender_pick':  {'hi': 'अब "Gender" वाले डिब्बे को दबाइए। महिला के लिए "Female" चुनिए, पुरुष के लिए "Male"।', 'mr': 'आता "Gender" चा डबा दाबा. महिलेसाठी "Female" निवडा, पुरुषासाठी "Male".'},
 '10_seat_pick':    {'hi': 'अब "Seat Preference" दबाइए। खिड़की चाहिए, तो "Window" चुनिए।', 'mr': 'आता "Seat Preference" दाबा. खिडकी हवी असेल, तर "Window" निवडा.'},
 '11_insurance_pick':{'hi': 'अब "Travel Insurance" दबाइए। बीमा पैंतालीस पैसे का है। लेना हो तो "Yes" चुनिए, नहीं तो "No"।', 'mr': 'आता "Travel Insurance" दाबा. विमा पंचेचाळीस पैशांचा आहे. घ्यायचा असेल तर "Yes" निवडा, नाहीतर "No".'},
 '11b_confirm_tick':{'hi': 'एक बात और। पक्की सीट न मिले तो टिकट न बने, ऐसा चाहिए? तो नीचे वाले छोटे चौकोर को दबाइए।', 'mr': 'अजून एक गोष्ट. पक्की जागा मिळाली नाही तर तिकीट बनू नये, असं हवंय? तर खालचा छोटा चौकोन दाबा.'},
 'r14_fix_back':    {'hi': 'ठीक है। फ़ोन का पीछे वाला बटन दबाइए, और नाम ठीक कीजिए।', 'mr': 'ठीक आहे. फोनचं मागचं बटण दाबा, आणि नाव दुरुस्त करा.'},
 'r15_fix_name':    {'hi': 'ठीक है। "Name" वाले डिब्बे को फिर से दबाइए, और सही नाम लिखिए।', 'mr': 'ठीक आहे. "Name" चा डबा पुन्हा दाबा, आणि बरोबर नाव लिहा.'},

 'r1_sorry':        {'hi': 'माफ़ कीजिए, मैं ठीक से सुन नहीं पाई।', 'mr': 'माफ करा, मला नीट ऐकू आलं नाही.'},
 'r5_trip_again':   {'hi': 'कोई बात नहीं। फिर से बोलिए, जैसे: पुणे से मुंबई, कल।', 'mr': 'काही हरकत नाही. पुन्हा सांगा, जसं: पुणे ते मुंबई, उद्या.'},
 'r7_trip_redo':    {'hi': 'ठीक है, फिर से बताइए। आपको कहाँ जाना है?', 'mr': 'ठीक आहे, पुन्हा सांगा. तुम्हाला कुठे जायचंय?'},
 'r9_other_trains': {'hi': 'बाकी गाड़ियों में AC की सीट खाली नहीं है। यही लें?', 'mr': 'बाकीच्या गाड्यांमध्ये AC ची जागा रिकामी नाही. हीच घ्यायची का?'},
 'r10_silence8':    {'hi': 'मैं सुन रही हूँ। आराम से बोलिए।', 'mr': 'मी ऐकते आहे. सावकाश बोला.'},
 'r11_silence16':   {'hi': 'मैं माइक बंद कर रही हूँ। जब चाहें, माइक वाला बटन दबाइए।', 'mr': 'मी माइक बंद करते. हवं तेव्हा माइकचं बटण दाबा.'},
 'r12_back_blocked':{'hi': 'यहाँ से पीछे नहीं जा सकते। आप पैसे न भरें, तो कोई पैसा नहीं कटेगा।', 'mr': 'इथून मागे जाता येत नाही. तुम्ही पैसे भरले नाहीत, तर काहीही कापलं जाणार नाही.'},
 'r13_wa_ready':    {'hi': 'राहुल के लिए मैसेज तैयार है। भेजने का बटन आप ख़ुद दबाइए।', 'mr': 'राहुलसाठी मेसेज तयार आहे. पाठवायचं बटण तुम्ही स्वतः दाबा.'},
 '16_guide_upi':    {'hi': 'UPI यहाँ है, बस इसे दबाइए। PIN आप ख़ुद डालिए। मैं सिर्फ़ दिखा रही हूँ, सुन नहीं रही।', 'mr': 'UPI इथे आहे, फक्त हे दाबा. PIN तुम्ही स्वतः टाका. मी फक्त दाखवतेय, ऐकत नाहीये.'},
}

def key():
    k = os.environ.get('CARTESIA_API_KEY')
    env = os.path.join(ROOT, '.env')
    if not k and os.path.exists(env):
        for line in open(env):
            if line.startswith('CARTESIA_API_KEY='): k = line.split('=', 1)[1].strip().strip('"\'')
    if not k: sys.exit('CARTESIA_API_KEY not set (env or .env at the repo root)')
    return k

def tts(k, lang, text, mp3):
    body = json.dumps({'model_id': 'sonic-3', 'transcript': text, 'language': lang,
        'voice': {'mode': 'id', 'id': VOICE[lang]}, 'generation_config': {'speed': 0.85},
        'output_format': {'container': 'wav', 'encoding': 'pcm_s16le', 'sample_rate': 44100}}).encode()
    req = urllib.request.Request('https://api.cartesia.ai/tts/bytes', body, method='POST',
        headers={'X-API-Key': k, 'Cartesia-Version': '2025-04-16', 'Content-Type': 'application/json'})
    raw = mp3 + '.wav'
    with urllib.request.urlopen(req, timeout=120) as r: open(raw, 'wb').write(r.read())
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-ar', '24000', '-ac', '1', '-b:a', '64k', mp3], check=True)
    os.remove(raw)

if __name__ == '__main__':
    k, force = key(), '--force' in sys.argv
    for name, by in LINES.items():
        for lang, text in by.items():
            p = os.path.join(AUDIO, lang, name + '.mp3')
            if force or not os.path.exists(p):
                try: tts(k, lang, text, p)
                except urllib.error.HTTPError as e: sys.exit(f'{lang}/{name}: HTTP {e.code} {e.read()[:300]!r}')
                print('rendered', lang, name)
