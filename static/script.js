const output=document.querySelector('#output'), entry=document.querySelector('#entry'), send=document.querySelector('#send'), statusEl=document.querySelector('#status'), start=document.querySelector('#start');
let active=false, busy=false, polling=false;
async function api(path, data){const r=await fetch(path,data===undefined?{}:{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});const j=await r.json();if(!r.ok)throw Error(j.error||'Erro no servidor');return j;}
function enable(v){entry.disabled=send.disabled=!v;}
async function refresh(){if(!active||busy||polling)return;polling=true;try{const s=await api('/state');if(output.textContent!==s.output){output.textContent=s.output;output.scrollTop=output.scrollHeight;}if(s.ended){active=false;enable(false);statusEl.textContent='Sessão encerrada.';}}catch(e){statusEl.textContent=e.message;}finally{polling=false;}}
start.onclick=async()=>{if(active&&!confirm('Reiniciar e apagar os dados desta sessão?'))return;busy=true;start.disabled=true;try{await api('/start',{});active=true;enable(true);entry.focus();statusEl.textContent='Sessão ativa';}catch(e){statusEl.textContent=e.message;}finally{busy=false;start.disabled=false;refresh();}};
document.querySelector('#form').onsubmit=async e=>{e.preventDefault();if(!active||busy)return;busy=true;send.disabled=true;try{await api('/send',{value:entry.value});entry.value='';entry.focus();}catch(e){statusEl.textContent=e.message;}finally{busy=false;enable(active);refresh();}};
setInterval(refresh,1000);
