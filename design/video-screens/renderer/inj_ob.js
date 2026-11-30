<script>
(function(){
  const [key,kk]=location.hash.slice(1).split(',');
  lang='hi'; G='f'; SF='f'; k=+(kk||1);
  const base=W('hi','f','f');
  const w=Object.assign(base,{
    nm:'शांता', spell:['शांता','शान्ता','संता'], addr:'शांता जी',
    nameRB:'आपका नाम शांता है? सही लिखा है?',
    addrQ:'मैं आपको शांता जी बुलाऊँ?', addrNote:'या कुछ और, जैसे शांता दीदी या कुलकर्णी जी।',
    ageRB:'70 से 79 साल। सही है?', ageOk:'हाँ, 70–79 सही है',
    cheer:'बहुत बढ़िया, शांता जी!', first:'चलिए, आज क्या करना है?'
  });
  const X={
    ...S,
    hearAfter: w=>S.hear(w).replace(' hl"','"').replace(/<span class="here">[^<]*<\/span>/,'')
       .replace(/<div class="lvl"[\s\S]*?<\/div>/,'<div class="lvl"><i class="f" style="height:12px"></i><i class="f" style="height:20px"></i><i class="f" style="height:28px"></i><i class="f" style="height:36px"></i><i style="height:44px"></i></div>'),
    hearAsk: w=>S.hear(w).replace(' hl"','"').replace(/<span class="here">[^<]*<\/span>/,'').replace(/<div class="sidetag">[\s\S]*?<\/div>/,''),
    speechNone: w=>{ SF='none'; const h=S.speech(w); SF='f'; return h; },
    ageListen: w=>ob(w,{mic:1, body:`${Q(w.ageQ)}${hint(w.ageHint)}${wave}${ageChips(w,-1)}`, foot:foot(w,{skip:1})}),
    helpersNone: w=>S.helpers(w).replace('class="c sel tall"','class="c tall"'),
    hNameListen: w=>ob(w,{mic:1, body:`${Q(w.hNameQ)}<div class="bigmic">${I.mic}</div><div class="listen">${w.listening}</div>${wave}`, foot:foot(w)}),
    trust3: w=>S.trust(w).replace('fact now','fact').replace(/<span class="spk">(<b><\/b>){3}<\/span>/,''),
    age: w=>ob(w,{mic:1, body:`${Q(w.ageQ)}${hint(w.ageHint)}${ageChips(w,3)}${hint(`<b>${w.ageRB}</b>`)}`, foot:foot(w,{skip:1, primary:w.ageOk, ok:1})}),
    close: w=>ob(w,{mic:1, body:`<div class="okc">${I.check}</div><div class="ctr"><div class="cheer">${w.cheer}</div>${hint(w.cheerSub)}</div>
      ${Q(w.first)}${wave}${chips([[I.mic,'बोलकर बताइए','mic'],[null,w.later]])}`, foot:foot(w)})
  };
  let html=X[key](w);
  document.body.style.background='#000';
  document.body.innerHTML='<div class="screen" style="width:390px;height:844px;border-radius:0">'+status()+html+navbar()+'</div>';
  document.body.style.setProperty('--k',k);
  document.querySelector('.screen').style.setProperty('--k',k);
  if(key==='trust3'){ // move the "now speaking" outline to promise 3
    const f=[...document.querySelectorAll('.fact')]; f[2].classList.add('now');
    f[2].lastElementChild.insertAdjacentHTML('beforeend','<span class="spk"><b></b><b></b><b></b></span>'); const b=document.querySelector('.ob-body'); b.scrollTop=b.scrollHeight;
  }
})();
</script>
</body>
