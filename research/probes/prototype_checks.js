// Paste into the DevTools console on design/prototype.html (served over http).
// Each function returns its result object.

async function checkFlowReachesPayment(lang = 'hi', budgetMs = 150000) {
  window.__played = [];
  window.Audio = class {
    constructor(src) { this.src = src; __played.push(src.split('/').slice(-2).join('/')); }
    play() { setTimeout(() => this.onended && this.onended(), 30); return Promise.resolve(); }
    pause() {}
  };
  const visited = [];
  new MutationObserver(() => {
    const id = document.getElementById('stepno').textContent.split(' · ')[1];
    if (visited[visited.length - 1] !== id) visited.push(id);
  }).observe(document.getElementById('stepno'), { childList: true, subtree: true, characterData: true });
  document.querySelector(`[data-l="${lang}"]`).click();
  document.getElementById('reset').click();
  document.getElementById('auto').click();
  const t0 = Date.now();
  while (__saathi.step !== 'payment' && Date.now() - t0 < budgetMs) await new Promise(r => setTimeout(r, 250));
  return {
    reachedPayment: __saathi.step === 'payment',
    stepsVisited: visited.length,
    mishearPlayed: __played.includes(`${lang}/r1_miss_age.mp3`),
    otherLanguageLeaked: __played.some(p => !p.startsWith(lang + '/')),
    stopCardFull: document.getElementById('card').classList.contains('full'),
  };
}

function checkLayouts() {
  const style = document.createElement('style');
  style.textContent = '.card{transition:none!important}.app{scroll-behavior:auto!important}';
  document.head.appendChild(style);
  const phone = document.querySelector('.phone');
  const problems = {};
  let checked = 0;
  for (const dir of ['bc', 'a', 'c']) {
    document.getElementById('screen').className = 'screen dir-' + dir;
    for (const [w, h] of [[390, 844], [360, 800], [360, 640], [320, 568]]) {
      phone.style.width = w + 'px';
      phone.style.height = h + 'px';
      for (const s of __saathi.STEPS) for (const L of ['hi', 'mr']) {
        lang = L; i = __saathi.STEPS.indexOf(s); capOverride = null; missed = false; render(false); checked++;
        const card = document.getElementById('card').getBoundingClientRect();
        const cap = document.querySelector('#card .cap');
        const btns = document.querySelector('#card .big').getBoundingClientRect();
        const app = document.getElementById('app').getBoundingClientRect();
        const t = document.querySelector('.hl');
        const tr = t && t.getBoundingClientRect();
        const r = {
          capOverflow: cap.scrollHeight - cap.clientHeight,
          buttonsInside: btns.bottom <= card.bottom + 1,
          targetVisible: !t || (tr.top >= app.top - 1 && tr.bottom <= Math.min(app.bottom, card.top) + 1),
        };
        if (r.capOverflow > 0 || !r.buttonsInside || !r.targetVisible) problems[`${dir}:${w}x${h}:${s.id}:${L}`] = r;
      }
    }
  }
  phone.style.width = ''; phone.style.height = ''; style.remove();
  return { checked, problems };
}
