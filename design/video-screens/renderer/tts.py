#!/usr/bin/env python3
"""Renders every Saathi line in VIDEO_SCRIPT.md with Cartesia Sonic (Sneha hi, Tanvi mr, speed 0.85).

  python3 design/video-screens/renderer/tts.py          # renders missing clips
  python3 design/video-screens/renderer/tts.py --force  # re-renders all

Reads CARTESIA_API_KEY from the environment or from .env at the repo root. The key is never printed or written out.
Writes design/video-screens/audio/saathi/<id>.wav (44.1 kHz mono) and lines.json (text + seconds).
Numbers are spelled out for the voice; the screen keeps digits.
"""
import json, os, subprocess, sys, urllib.request, wave

R = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(R), 'audio', 'saathi')
ROOT = os.path.abspath(os.path.join(R, '..', '..', '..'))   # repo root
VOICE = {'hi': '6b02ffe5-e3cb-48c0-a023-c72f85953375',      # Sneha - Empathetic Voice
         'mr': '6885d235-07d5-4003-babe-b55e03eb88a3'}      # Tanvi - Responsive Assistant
SPEED = 0.85

# (id = screen number + beat, language, text the voice reads)
LINES = [
 ('03_language_ask','hi','अपनी भाषा चुनिए।'),
 ('04_language_confirm','hi','नमस्ते! हिंदी ठीक है?'),
 ('05_volume_ask','hi','क्या मेरी आवाज़ साफ़ सुनाई दे रही है?'),
 ('06_volume_press_here','hi','यहाँ दबाइए।'),
 ('07_volume_sample','hi','हर बार दबाने पर मैं थोड़ा बोलूँगी, ताकि आप सुन सकें।'),
 ('08a_trust_hello','hi','नमस्ते! मैं साथी हूँ, फ़ोन में चलने वाली एक मशीन।'),
 ('08b_trust_promise1','hi','हर बटन आपके हाथ से ही दबेगा। मैं सिर्फ़ बताऊँगी।'),
 ('09_trust_promise3','hi','मैं कभी OTP या PIN नहीं माँगूँगी। कोई भी माँगे, मत बताइए।'),
 ('10_name_ask','hi','आपका नाम क्या है?'),
 ('11_name_readback','hi','आपका नाम शांता है? सही लिखा है?'),
 ('12_address','hi','मैं आपको शांता जी बुलाऊँ?'),
 ('13_speech_form_ask','hi','मैं आपसे कैसे बात करूँ?'),
 ('15_age_ask','hi','आपकी उम्र कितनी है?'),
 ('16_age_readback','hi','सत्तर से उन्यासी साल। सही है?'),
 ('17_helpers_ask','hi','जब पैसे भेजने हों या फ़ोन में मदद चाहिए, तो आप किसे बुलाती हैं?'),
 ('19_helper_name_ask','hi','आपके बेटे का नाम?'),
 ('20_helper_name_readback','hi','बेटे का नाम राहुल। सही है?'),
 ('21_done','hi','बहुत बढ़िया, शांता जी! आप तो पूरी तैयार हो गईं।'),
 ('22_listening','hi','जी शांता जी, बोलिए! मैं सुन रही हूँ। आराम से, कोई जल्दी नहीं।'),
 ('23_confirm_trip','hi','ठीक है शांता जी! तो कल, सोमवार तीस नवंबर, पुणे से मुंबई की ट्रेन टिकट। सही है?'),
 ('24_search_ring','hi','अब बैंगनी घेरे में, Search Trains वाला बटन दबाइए।'),
 ('25_results_ask','hi','तीन गाड़ियाँ मिलीं। सबसे पहली डेक्कन क्वीन, सुबह सात बजकर पंद्रह मिनट पर। यही लें?'),
 ('26a_pick_class','hi','एकदम बढ़िया, शांता जी! अब बैंगनी घेरे वाले डिब्बे को दबाइए।'),
 ('26b_pick_class_detail','hi','यह AC कुर्सी वाला डिब्बा है। पैंतालीस सीटें खाली हैं, दो सौ पचासी रुपये। आराम से जाएँगी।'),
 ('27_login_mic_off','hi','यूज़रनेम और पासवर्ड आप ख़ुद टाइप कीजिए। तब तक मैं माइक बंद रख रही हूँ। हो जाए तो, बस हो गया, दबाइए।'),
 ('29_seat_ask','hi','सीट कहाँ चाहिए, शांता जी? खिड़की के पास, रास्ते की तरफ़, या कोई भी चलेगी?'),
 ('30a_seat_missed','hi','माफ़ कीजिए शांता जी, ठीक से सुनाई नहीं दिया। सीट कहाँ चाहिए? खिड़की के पास, रास्ते की तरफ़, या कोई भी चलेगी?'),
 ('30b_seat_or_tap','hi','बोलकर बताइए, या बैंगनी घेरे वाले डिब्बे को दबाकर ख़ुद चुनिए।'),
 ('31_seat_done','hi','एकदम बढ़िया, शांता जी! अब बैंगनी घेरे वाला Continue बटन दबाइए।'),
 ('32a_payment_stop','hi','शांता जी, अब पैसे वाला हिस्सा आया। यह आप अपने हाथ से कीजिए।'),
 ('32b_payment_not_listening','hi','मैं साथ हूँ, पर अब सुन नहीं रही। PIN और OTP सुरक्षित हैं।'),
 ('33_scam_warning','hi','मैं कभी PIN या OTP नहीं पूछूँगी। कोई भी पूछे, चाहे जानी-पहचानी आवाज़ में, मत बताइए।'),
 # short cuts for the 3-minute edit
 ('27s_login_mic_off','hi','यूज़रनेम और पासवर्ड आप ख़ुद टाइप कीजिए। तब तक मैं माइक बंद रख रही हूँ।'),
 ('30s_seat_missed','hi','माफ़ कीजिए शांता जी, ठीक से सुनाई नहीं दिया। फिर से बताइए?'),
 ('31s_seat_done','hi','अब बैंगनी घेरे वाला Continue बटन दबाइए।'),
 ('35_mr_pick_class','mr','एकदम छान, शांताताई! आता जांभळ्या वर्तुळातला डबा दाबा.'),
]

def key():
    k = os.environ.get('CARTESIA_API_KEY')
    if not k and os.path.exists(os.path.join(ROOT, '.env')):
        for line in open(os.path.join(ROOT, '.env')):
            if line.startswith('CARTESIA_API_KEY='): k = line.split('=', 1)[1].strip().strip('"\'')
    if not k: sys.exit('CARTESIA_API_KEY not set (env or .env at the repo root)')
    return k

def tts(k, lang, text, path):
    body = json.dumps({'model_id': 'sonic-3', 'transcript': text, 'language': lang,
        'voice': {'mode': 'id', 'id': VOICE[lang]}, 'generation_config': {'speed': SPEED},
        'output_format': {'container': 'wav', 'encoding': 'pcm_s16le', 'sample_rate': 44100}}).encode()
    req = urllib.request.Request('https://api.cartesia.ai/tts/bytes', body, method='POST',
        headers={'X-API-Key': k, 'Cartesia-Version': '2025-04-16', 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=120) as r: open(path + '.raw', 'wb').write(r.read())
    fix_header(path + '.raw', path)

def fix_header(src, dst):
    # streamed WAVs carry a placeholder length; ffmpeg rewrites a correct header
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-c:a', 'pcm_s16le', dst], check=True)
    os.remove(src)

def secs(path):
    with wave.open(path) as w: return round(w.getnframes() / w.getframerate(), 2)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    k, force, meta = key(), '--force' in sys.argv, []
    for i, lang, text in LINES:
        p = os.path.join(OUT, f'{i}.wav')
        if force or not os.path.exists(p):
            try: tts(k, lang, text, p)
            except urllib.error.HTTPError as e: sys.exit(f'{i}: HTTP {e.code} {e.read()[:300]!r}')
        meta.append({'id': i, 'lang': lang, 'text': text, 'seconds': secs(p)})
        print(f'{meta[-1]["seconds"]:5.2f}s  {i}')
    json.dump(meta, open(os.path.join(OUT, 'lines.json'), 'w'), ensure_ascii=False, indent=1)
    print(f'total {sum(m["seconds"] for m in meta):.1f}s, {len(meta)} clips -> {OUT}')
