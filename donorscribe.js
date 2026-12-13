document.querySelectorAll('button[data-copy]').forEach(function(b){
  b.addEventListener('click',function(){
    var v=b.getAttribute('data-copy'),old=b.textContent;
    var done=function(){b.textContent=b.getAttribute('data-done');setTimeout(function(){b.textContent=old},2000)};
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(v).then(done)}
    else{var r=document.createRange();r.selectNodeContents(document.getElementById('iban-val'));var s=getSelection();s.removeAllRanges();s.addRange(r);try{document.execCommand('copy');done()}catch(x){}}
  });
});
