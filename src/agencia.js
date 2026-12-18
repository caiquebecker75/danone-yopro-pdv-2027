/* telas da agência: capa do capítulo leva às telas, depoimento em vídeo no celular */
(function(){
  const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
  const telas=$$('#stage .tela'),vai=i=>{if(i>=0)location.hash='#'+(i+1);};
  $$('.tela.ag-s-cap').forEach(c=>{
    const i0=telas.indexOf(c);
    $$('.ag-trilha-cap span',c).forEach(s=>{s.dataset.cursor='Ir';s.addEventListener('click',e=>{e.stopPropagation();vai(telas.findIndex(t=>t.dataset.capitulo===s.dataset.capn));});});
    $$('.ag-dentro li',c).forEach((li,k)=>{li.dataset.cursor='Ir';li.addEventListener('click',e=>{e.stopPropagation();vai(i0+1+k);});});
  });
  const v=$('#vidDep');if(!v)return;
  const cel=v.closest('.ag-celular'),pr=$('#progDep'),t=v.closest('.tela');
  const alterna=e=>{e.stopPropagation();if(v.paused)v.play();else v.pause();};
  $('#playDep').addEventListener('click',alterna);v.addEventListener('click',alterna);
  v.addEventListener('play',()=>cel.classList.add('tocando'));
  v.addEventListener('pause',()=>cel.classList.remove('tocando'));
  v.addEventListener('ended',()=>{cel.classList.remove('tocando');v.load();});
  v.addEventListener('timeupdate',()=>{pr.style.width=(v.duration?v.currentTime/v.duration*100:0)+'%';});
  const vids=$$('#filaVid .ag-vid');
  vids.forEach(b=>b.addEventListener('click',e=>{
    e.stopPropagation();vids.forEach(x=>x.classList.toggle('on',x===b));
    v.pause();v.poster=b.dataset.poster;v.src=b.dataset.src;pr.style.width='0';
    $('#durDep').textContent='Assistir · '+b.dataset.dur;v.play();
  }));
  new MutationObserver(()=>{if(!t.classList.contains('ativa'))v.pause();}).observe(t,{attributes:true,attributeFilter:['class']});
})();
