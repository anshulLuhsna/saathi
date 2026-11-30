"""Measure speech segments in every Saathi clip so live.html can sync captions and actions to the audio.
Usage (from wispr/design):
  python3 tools/clip_timing.py                          print JSON {lang:{clip:{d:dur, seg:[[start,end],..]}}}
  python3 tools/clip_timing.py --inject prototype-live.html   write timing + base64 clips into the page (re-run after re-rendering clips)"""
import json, re, subprocess, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent / 'audio'
out = {}
for lang in ('hi', 'mr'):
    out[lang] = {}
    for f in sorted((root / lang).glob('*.mp3')):
        d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)]))
        log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(f), '-af', 'silencedetect=noise=-38dB:d=0.12', '-f', 'null', '-'],
                             capture_output=True, text=True).stderr
        st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]
        en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
        sil = list(zip(st, en + [d] * (len(st) - len(en))))
        seg, t = [], 0.0
        for a, b in sil:
            if a - t > 0.05: seg.append([round(t, 3), round(a, 3)])
            t = b
        if d - t > 0.05: seg.append([round(t, 3), round(d, 3)])
        out[lang][f.stem] = {'d': round(d, 3), 'seg': seg}
js = json.dumps(out, ensure_ascii=False, separators=(',', ':'))
if len(sys.argv) == 3 and sys.argv[1] == '--inject':
    page = pathlib.Path(sys.argv[2]); html = page.read_text()
    new, n = re.subn(r'/\*TIMING\*/.*?/\*END\*/', lambda m: '/*TIMING*/' + js + '/*END*/', html, flags=re.S)
    if n != 1: sys.exit('TIMING placeholder not found')
    import base64
    aud = {l: {f.stem: 'data:audio/mpeg;base64,' + base64.b64encode(f.read_bytes()).decode() for f in sorted((root / l).glob('*.mp3'))} for l in ('hi', 'mr')}
    new, n = re.subn(r'/\*AUDIO\*/.*?/\*END-AUDIO\*/', lambda m: '/*AUDIO*/' + json.dumps(aud, separators=(',', ':')) + '/*END-AUDIO*/', new, flags=re.S)
    if n != 1: sys.exit('AUDIO placeholder not found')
    page.write_text(new); print(f'injected timing for {sum(len(v) for v in out.values())} clips into {page}')
else:
    print(js)
