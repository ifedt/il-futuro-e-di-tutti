document.querySelectorAll('button[data-copy]').forEach(function(b){
  b.addEventListener('click',function(){
    var v=b.getAttribute('data-copy'),old=b.textContent;
    var done=function(){b.textContent=b.getAttribute('data-done');setTimeout(function(){b.textContent=old},2000)};
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(v).then(done)}
    else{var r=document.createRange();r.selectNodeContents(document.getElementById('iban-val'));var s=getSelection();s.removeAllRanges();s.addRange(r);try{document.execCommand('copy');done()}catch(x){}}
  });
});

// Pagina DonorScribe: il pulsante «Richiedi la licenza» si attiva solo dopo aver spuntato la dichiarazione di residenza.
// (Senza JavaScript il pulsante resta attivo; il modulo controlla comunque la dichiarazione, e il server il paese.)
(function(){
  var box=document.getElementById('ds-terr-ok'),btn=document.getElementById('ds-req');
  if(!box||!btn)return;
  var href=btn.getAttribute('href');
  function sync(){
    if(box.checked){btn.setAttribute('href',href);btn.removeAttribute('aria-disabled');btn.classList.remove('ds-off');btn.removeAttribute('tabindex')}
    else{btn.removeAttribute('href');btn.setAttribute('aria-disabled','true');btn.classList.add('ds-off');btn.setAttribute('tabindex','-1')}
  }
  box.addEventListener('change',sync);
  btn.addEventListener('click',function(e){if(!box.checked){e.preventDefault();box.focus()}});
  sync();
})();

// Riquadri a scomparsa: se si arriva con un'ancora (#sempre-accanto ecc.) il riquadro si apre da solo
(function(){
  function apri(){
    var id=decodeURIComponent((location.hash||'').slice(1)); if(!id)return;
    var el=document.getElementById(id); if(!el)return;
    var d=el.closest('details.ds-compatta')||el.querySelector('details.ds-compatta');
    if(d){d.open=true; el.scrollIntoView();}
  }
  addEventListener('hashchange',apri); apri();
})();
