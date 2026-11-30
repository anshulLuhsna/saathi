<script>
(function(){
  const [key,l]=location.hash.slice(1).split(',');
  lang=l||'hi'; G='f'; AI=0;
  const w=W(lang,G,AI);
  const n='शांता जी';
  const noRing = h => h.replace('<span class="hl">','<span>').replace(/<span class="here[^"]*">[^<]*<\/span>/,'');
  const searchHL = () => search(true).replace('<button class="btn-or">Search Trains</button>',
     `<button class="btn-or hl" style="background:var(--orange);position:relative">Search Trains${tag(w)}</button>`);
  const login = () => `${appbar('Login')}<div class="pform"><h3>Sign in to continue</h3>
     <div class="inp ph hl">User Name${tag(w)}</div><div class="inp ph" style="margin-top:40px">Password 🔒</div><div class="inp ph">Captcha</div>
     <button class="btn-or">Sign In</button></div>${foot}`;
  const loginFilled = () => `${appbar('Login')}<div class="pform"><h3>Sign in to continue</h3>
     <div class="inp">shanta.kulkarni</div><div class="inp">••••••••</div><div class="inp">7K3QP</div>
     <button class="btn-or">Sign In</button></div>${foot}`;
  const paxDone = () => `${appbar('Passenger Details')}<div class="pform"><h3>12124 · PUNE → CSMT · CC · 30 Nov</h3>
     <div class="inp">Shanta Kulkarni</div><div class="two"><div class="inp">70</div><div class="inp">Female</div></div>
     <div class="inp">Window ▾</div><div class="inp">India</div>
     <button class="btn-or hl" style="background:var(--orange);position:relative">Continue${tag(w)}</button></div>${foot}`;
  const rahul = () => `${appbar('Aai','#1f7a5a')}<div style="flex:1;background:#efe7dc;padding:16px 12px;font-family:'Noto Sans Devanagari',Inter,sans-serif;height:100%">
     <div style="text-align:center;font:600 12px Inter,sans-serif;color:#475467;margin-bottom:12px">Today</div>
     <div style="background:#fff;border-radius:4px 14px 14px 14px;padding:10px 12px;max-width:86%;font-size:16px;line-height:1.55;box-shadow:0 1px 1px rgba(0,0,0,.12)">
       राहुल, मैं ट्रेन टिकट के पैसे भर रही हूँ:<br><b>पुणे → मुंबई · सोमवार, 30 नवंबर</b><br>डेक्कन क्वीन · सुबह 7:15 · खिड़की वाली सीट<br><b style="font-size:20px">₹285</b>
       <div style="font:12px Inter,sans-serif;color:#667085;margin-top:6px">Sent with Saathi · 9:41</div></div>
     <div style="background:#d9fdd3;border-radius:14px 4px 14px 14px;padding:10px 12px;max-width:70%;margin:12px 0 0 auto;font-size:16px;box-shadow:0 1px 1px rgba(0,0,0,.12)">वाह आई! आपने ख़ुद कर लिया 👏<div style="font:12px Inter,sans-serif;color:#667085;margin-top:4px;text-align:right">9:42</div></div></div>`;
  const X = {
    listen: S.listen, confirm: S.confirm, step: S.step, miss: S.miss, pay: S.pay, payScroll: S.pay,
    search: w => withApp(searchHL(), card(w,{mic:0, cap:"अब बैंगनी घेरे में, “Search Trains” वाला बटन दबाइए।", controls:ctlIdle(w)})),
    results: w => withApp(noRing(results(w)), card(w,{mic:1, cap:'तीन गाड़ियाँ मिलीं। सबसे पहली डेक्कन क्वीन, सुबह 7:15 बजे। यही लें?', answer:A.yesno(w), controls:ctlAsk(w)})),
    login: w => withApp(login(), card(w,{mic:0, cap:'यूज़रनेम और पासवर्ड आप ख़ुद टाइप कीजिए। तब तक मैं माइक बंद रख रही हूँ।',
       det:'हो जाए तो “बस, हो गया” दबाइए।', controls:btns([[I.check,w.done,'live'],[I.again,w.again,'rep']])})),
    loginFilled: w => withApp(loginFilled(), card(w,{mic:0, cap:'यूज़रनेम और पासवर्ड आप ख़ुद टाइप कीजिए। तब तक मैं माइक बंद रख रही हूँ।',
       det:'हो जाए तो “बस, हो गया” दबाइए।', controls:btns([[I.check,w.done,'live'],[I.again,w.again,'rep']])})),
    seatAsk: w => withApp(passenger(w), card(w,{mic:1, cap:`सीट कहाँ चाहिए, ${n}: खिड़की के पास, रास्ते की तरफ़, या कोई भी चलेगी?`, extra:wave, controls:ctlAsk(w)})),
    seatDone: w => withApp(paxDone(), card(w,{mic:0, cheer:`एकदम बढ़िया, ${n}!`, cap:'अब बैंगनी घेरे वाला “Continue” बटन दबाइए।', controls:ctlIdle(w)})),
    rahul: w => `<div class="app" style="display:flex;flex-direction:column">${rahul()}</div>`
  };
  document.body.style.background='#000';
  document.body.innerHTML='<div class="screen" style="width:390px;height:844px;border-radius:0">'+status()+X[key](w)+navbar()+'</div>';
  const app=document.querySelector('.app'), h=app&&app.querySelector('.hl');
  if(h) app.scrollTop=Math.max(0,h.offsetTop-70);
  if(key==='payScroll'){ const c=document.querySelector('.card'); c.scrollTop=c.scrollHeight; }
})();
</script>
</body>
