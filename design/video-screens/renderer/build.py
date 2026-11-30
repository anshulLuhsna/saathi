#!/usr/bin/env python3
"""Builds the demo-video screens and a silent animatic, in film order (VIDEO_SCRIPT.md).

  python3 design/video-screens/renderer/build.py            # screens + animatic
  python3 design/video-screens/renderer/build.py --screens  # screens only

Screens come from mockups-v2.html and onboarding-mockups.html, with inj_*.js appended.
Needs google-chrome-stable, ImageMagick (magick) and ffmpeg.
"""
import os, subprocess, sys, tempfile, shutil

R = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(R)                       # design/video-screens
M = os.path.dirname(OUT)                       # design/
ANI = os.path.join(OUT, 'animatic')
FONT = '/usr/share/fonts/noto/NotoSans-Regular.ttf'
FONTB = '/usr/share/fonts/noto/NotoSans-Bold.ttf'

# (file, page#key, text scale, seconds, act label, English subtitle)
K = '1.25'
SCREENS = [
 ('01_ob_text_size_before','ob#size','1',1.5,'Onboarding · text size','Step one: text she can actually read.'),
 ('02_ob_text_size_after','ob#size',K,1.5,'Onboarding · text size','She taps A+ and the word grows.'),
 ('03_ob_language_ask','ob#langAsk',K,2,'Onboarding · language','Choose your language.'),
 ('04_ob_language_confirm','ob#langOk',K,2,'Onboarding · language','Hello! Is Hindi right?  ·  "Yes."'),
 ('05_ob_volume_ask','ob#hearAsk',K,2,'Onboarding · volume','Can you hear my voice clearly?  ·  "It\'s a bit soft…"'),
 ('06_ob_volume_ring','ob#hear',K,2,'Onboarding · volume','Press here.'),
 ('07_ob_volume_louder','ob#hearAfter',K,2,'Onboarding · volume','She taps louder herself. The bars rise.'),
 ('08_ob_trust_promise1','ob#trust',K,6,'Onboarding · trust','I\'m Saathi, a machine that runs in your phone. Every button is pressed by your own hand. I only explain.'),
 ('09_ob_trust_promise3','ob#trust3',K,4,'Onboarding · trust','I\'ll never ask for an OTP or PIN. If anyone asks, don\'t tell them.'),
 ('10_ob_name_listening','ob#nameListen',K,3,'Onboarding · name','What\'s your name?  ·  "Shanta Kulkarni."'),
 ('11_ob_name_readback','ob#nameRB',K,2,'Onboarding · name','Your name is Shanta? Is it spelt right?  ·  "Yes."'),
 ('12_ob_address','ob#addr',K,3,'Onboarding · name','Shall I call you Shanta ji?'),
 ('13_ob_speech_form_ask','ob#speechNone',K,1,'Onboarding · speech form','How should I speak to you?'),
 ('14_ob_speech_form','ob#speech',K,1,'Onboarding · speech form','She picks the form of address used for a woman.'),
 ('15_ob_age_listening','ob#ageListen',K,1,'Onboarding · age','How old are you?  ·  "Seventy."'),
 ('16_ob_age','ob#age',K,1,'Onboarding · age','70 to 79. Is that right?'),
 ('17_ob_helpers_ask','ob#helpersNone',K,0.75,'Onboarding · helper','When you need help with the phone, whom do you call?'),
 ('18_ob_helpers','ob#helpers',K,0.75,'Onboarding · helper','"My son."'),
 ('19_ob_helper_name_listening','ob#hNameListen',K,0.75,'Onboarding · helper','Your son\'s name?  ·  "Rahul."'),
 ('20_ob_helper_name','ob#hName',K,0.75,'Onboarding · helper','Your son\'s name is Rahul. Right?'),
 ('21_ob_done','ob#close',K,2,'Onboarding · done','Well done, Shanta ji! You\'re all set.'),
 ('22_bk_listening_home','v2#listen,hi','1',7,'Booking · say it','Go ahead, Shanta ji, I\'m listening. No hurry.  ·  "Tomorrow I\'m going to Sudha didi\'s in Mumbai. I need a Pune to Mumbai ticket."'),
 ('23_bk_confirm_trip','v2#confirm,hi','1',7,'Booking · confirm','So: tomorrow, Monday 30 November, Pune to Mumbai. Right?  ·  "Yes, right."'),
 ('24_bk_search_ring','v2#search,hi','1',5,'Booking · guided tap','Now press the "Search Trains" button in the purple ring.'),
 ('25_bk_results_ask','v2#results,hi','1',6,'Booking · choose','Three trains. The first is Deccan Queen at 7:15. Take this one?  ·  "Yes. We always took the Deccan Queen."'),
 ('26_bk_pick_class','v2#step,hi','1',7,'Booking · guided tap','Great, Shanta ji! Press the box in the purple ring. AC chair car, 45 seats free, ₹285.'),
 ('27_bk_login_mic_off','v2#login,hi','1',4,'Booking · password','Type your username and password yourself. My mic stays off until then.'),
 ('28_bk_login_filled','v2#loginFilled,hi','1',3,'Booking · password','She types it herself, then taps "Done".'),
 ('29_bk_seat_ask','v2#seatAsk,hi','1',6,'Booking · seat','Where would you like to sit: window, aisle, or any?  ·  (the pressure cooker whistles)'),
 ('30_bk_seat_missed','v2#miss,hi','1',7,'Booking · recovery','Sorry, Shanta ji, I didn\'t catch that…  ·  "Window, please."'),
 ('31_bk_seat_done','v2#seatDone,hi','1',5,'Booking · guided tap','Great! Now press "Continue".'),
 ('32_bk_payment_stop','v2#pay,hi','1',9,'Booking · money','Shanta ji, this is the money part. Do it with your own hands. I\'m here, but not listening.'),
 ('33_bk_payment_whatsapp','v2#payScroll,hi','1',7,'Booking · money','I\'ll never ask for your PIN or OTP, even in a familiar voice.  ·  She taps "WhatsApp Rahul".'),
 ('34_rahul_message','v2#rahul,hi','1',7,'Rahul, in Bengaluru','"Wow, Aai! You did it yourself"  ·  Shanta: "Now I do it myself."'),
 ('35_mr_pick_class','v2#step,mr','1',0,'',''),   # used in the side-by-side card below
]

# live-action and edit cards for the animatic, keyed by where they go
CARDS_BEFORE = [
 (5,'Act 1 · LIVE ACTION','Wall calendar: 30 Nov circled, "Sudha didi 75". Pull back to Shanta at the table.','VO: "Tomorrow, Shanta ji\'s elder sister turns seventy-five, in Mumbai."'),
 (15,'Act 1 · LIVE ACTION','Split screen: Shanta on the phone, Rahul at his Bengaluru desk.','"Mum, press the green button at the top right." · "It\'s all English…" · "Leave it, I\'ll do it tonight."'),
 (8,'Act 1 · LIVE ACTION','Mobile shop: an assistant asks for her phone and her OTP. She pulls it back.','"Handing over the phone and OTP is how many scams start."'),
 (4,'Act 1 · TEXT CARD','~60 million Indians over 60 have a smartphone. Apps aren\'t built for them.','VO: "What if her phone could explain, patiently, without ever taking control?"'),
 (4,'TITLE','Saathi','a voice guide for India\'s elders'),
]
CARDS_AFTER = [
 (8,'Act 4 · SIDE BY SIDE','Hindi and Marathi, the same card.','VO: "Hindi and Marathi today. The same card works on any app, in more Indian languages next."'),
 (8,'Act 4 · SCREEN RECORDING','Terminal: docker compose up, no .env. Browser opens localhost:3000.','VO: "One command, no API keys."'),
 (6,'END CARD','Saathi · Guides, never pays.','GitHub link · Demo app. Not affiliated with IRCTC.'),
]

def sh(*a): subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def render_screens(tmp):
    for src, inj, out in [('onboarding-mockups.html','inj_ob.js','ob.html'),('mockups-v2.html','inj_v2.js','v2.html')]:
        page = open(os.path.join(M, src)).read().replace('</body>', open(os.path.join(R, inj)).read(), 1)
        open(os.path.join(tmp, out), 'w').write(page)
    for f in os.listdir(OUT):
        if f.endswith('.png'): os.remove(os.path.join(OUT, f))
    for name, page, k, *_ in SCREENS:
        base, key = page.split('#')
        h = f'{key},{k}' if base == 'ob' else key
        sh('google-chrome-stable','--headless=new','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=2',
           '--window-size=390,844','--virtual-time-budget=4300',f'--screenshot={OUT}/{name}.png',f'file://{tmp}/{base}.html#{h}')
        print('screen', name)

def text_panel(tmp, i, label, line1, line2, w=900):
    p = f'{tmp}/t{i}.png'
    sh('magick','-size',f'{w}x900','xc:none',
       '(','-background','none','-fill','#9aa4b8','-font',FONTB,'-pointsize','34','-size',f'{w}x','caption:'+label,')','-geometry','+0+0','-composite',
       '(','-background','none','-fill','#ffffff','-font',FONTB,'-pointsize','50','-size',f'{w}x','caption:'+line1,')','-geometry','+0+70','-composite',
       '(','-background','none','-fill','#c9d1e0','-font',FONT,'-pointsize','38','-size',f'{w}x','caption:'+line2,')','-gravity','northwest','-geometry','+0+520','-composite',p)
    return p

def frame_card(tmp, i, label, line1, line2):
    out = f'{tmp}/f{i:03d}.png'
    t = text_panel(tmp, i, label, line1, line2, 1500)
    sh('magick','-size','1920x1080','xc:#11141b',t,'-geometry','+210+160','-composite',out)
    return out

def frame_screen(tmp, i, png, label, sub):
    out = f'{tmp}/f{i:03d}.png'
    t = text_panel(tmp, i, label, sub, os.path.basename(png).replace('.png',''))
    sh('magick','-size','1920x1080','xc:#11141b','(',png,'-resize','x1000',')','-geometry','+240+40','-composite',t,'-geometry','+840+120','-composite',out)
    return out

def frame_side(tmp, i, a, b, label, l1, l2):
    out = f'{tmp}/f{i:03d}.png'
    t = text_panel(tmp, i, label, l1, l2, 760)
    sh('magick','-size','1920x1080','xc:#11141b','(',a,'-resize','x1000',')','-geometry','+120+40','-composite',
       '(',b,'-resize','x1000',')','-geometry','+620+40','-composite',t,'-geometry','+1130+120','-composite',out)
    return out

def animatic(tmp):
    os.makedirs(ANI, exist_ok=True)
    frames, i = [], 0
    for d, *txt in CARDS_BEFORE: frames.append((frame_card(tmp, i, *txt), d)); i += 1
    for name, _, _, d, label, sub in SCREENS:
        if d: frames.append((frame_screen(tmp, i, f'{OUT}/{name}.png', label, sub), d)); i += 1
    d, *txt = CARDS_AFTER[0]
    frames.append((frame_side(tmp, i, f'{OUT}/26_bk_pick_class.png', f'{OUT}/35_mr_pick_class.png', *txt), d)); i += 1
    for d, *txt in CARDS_AFTER[1:]: frames.append((frame_card(tmp, i, *txt), d)); i += 1
    lst = f'{tmp}/list.txt'
    with open(lst, 'w') as f:
        for p, d in frames: f.write(f"file '{p}'\nduration {d}\n")
        f.write(f"file '{frames[-1][0]}'\n")
    sh('ffmpeg','-y','-f','concat','-safe','0','-i',lst,'-vf','fps=30,format=yuv420p','-t',str(sum(d for _, d in frames)),'-c:v','libx264','-crf','20',f'{ANI}/saathi_animatic.mp4')
    print('animatic', f'{ANI}/saathi_animatic.mp4', 'total', sum(d for _, d in frames), 's')

if __name__ == '__main__':
    tmp = tempfile.mkdtemp()
    try:
        render_screens(tmp)
        if '--screens' not in sys.argv: animatic(tmp)
    finally:
        shutil.rmtree(tmp)
