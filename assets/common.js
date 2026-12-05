const $=s=>document.querySelector(s);
const fmt=(x,d=2)=>{if(x===null||x===undefined||Number.isNaN(x)||!Number.isFinite(x))return '—';return (+x).toLocaleString('en-US',{maximumFractionDigits:d,minimumFractionDigits:0})};
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const rows=(a,head)=>'<table>'+(head?'<tr>'+head.map(h=>'<th>'+h+'</th>').join('')+'</tr>':'')+a.map(r=>'<tr>'+r.map(c=>'<td>'+c+'</td>').join('')+'</tr>').join('')+'</table>';
const bad=m=>'<span class="bad">'+m+'</span>';
const need=(...a)=>a.some(x=>x===''||x===undefined||x===null||(typeof x==='number'&&Number.isNaN(x)));
const MISSING='<span class="warn">أدخل كل القيم المطلوبة بأرقام صحيحة.</span>';
const copyText=t=>{if(navigator.clipboard&&window.isSecureContext)return navigator.clipboard.writeText(t);const a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();document.execCommand('copy');a.remove();return Promise.resolve()};
const dl=(name,text,mime='text/plain')=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type:mime+';charset=utf-8'}));a.download=name;a.click()};
const readFile=(f,as='text')=>new Promise((ok,no)=>{const r=new FileReader();r.onload=()=>ok(r.result);r.onerror=no;as==='url'?r.readAsDataURL(f):as==='buf'?r.readAsArrayBuffer(f):r.readAsText(f)});
const loadImg=f=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src=URL.createObjectURL(f)});
const hex=b=>[...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('');
const AR='٠١٢٣٤٥٦٧٨٩';
function numAr(n){n=Math.floor(Math.abs(n));if(n===0)return 'صفر';const U=['','واحد','اثنان','ثلاثة','أربعة','خمسة','ستة','سبعة','ثمانية','تسعة','عشرة','أحد عشر','اثنا عشر','ثلاثة عشر','أربعة عشر','خمسة عشر','ستة عشر','سبعة عشر','ثمانية عشر','تسعة عشر'];const Tn=['','','عشرون','ثلاثون','أربعون','خمسون','ستون','سبعون','ثمانون','تسعون'];const H=['','مائة','مئتان','ثلاثمائة','أربعمائة','خمسمائة','ستمائة','سبعمائة','ثمانمائة','تسعمائة'];
function b3(x){const p=[];const h=Math.floor(x/100),r=x%100;if(h)p.push(H[h]);if(r){if(r<20)p.push(U[r]);else{const u=r%10,t=Math.floor(r/10);p.push(u?U[u]+' و'+Tn[t]:Tn[t])}}return p.join(' و')}
const sc=[['',''],['ألف','ألفان','آلاف'],['مليون','مليونان','ملايين'],['مليار','ملياران','مليارات']];const parts=[];let i=0;while(n>0){parts.push(n%1000);n=Math.floor(n/1000)}
const out=[];for(let k=parts.length-1;k>=0;k--){const x=parts[k];if(!x)continue;if(k===0){out.push(b3(x));continue}const s=sc[k];if(x===1)out.push(s[0]);else if(x===2)out.push(s[1]);else if(x<=10)out.push(b3(x)+' '+s[2]);else out.push(b3(x)+' '+s[0])}return out.join(' و')}
function buildTool(cfg,run){
 const box=$('#inputs'),res=$('#res');const els={};
 cfg.inputs.forEach(i=>{
  const w=document.createElement('div');const l=document.createElement('label');l.textContent=i.label;l.htmlFor='f_'+i.id;let e;
  if(i.type==='t'){e=document.createElement('textarea');e.value=i.default||'';e.placeholder=i.ph||''}
  else if(i.type==='s'){e=document.createElement('select');i.opts.forEach(o=>{const op=document.createElement('option');op.value=o[1];op.textContent=o[0];e.appendChild(op)});e.value=i.default}
  else if(i.type==='k'){e=document.createElement('input');e.type='checkbox';e.checked=!!i.default;l.style.display='inline-block';l.style.marginInlineEnd='8px'}
  else if(i.type==='r'){e=document.createElement('input');e.type='range';e.min=i.min;e.max=i.max;e.value=i.default}
  else{e=document.createElement('input');e.type={n:'number',i:'text',d:'date',dt:'datetime-local',c:'color',f:'file'}[i.type];if(i.type==='n'){e.step='any';e.inputMode='decimal'}if(i.type==='f'){e.multiple=!!i.multiple;e.accept=i.accept||'*/*'}if(i.type!=='f')e.value=i.default||'';e.placeholder=i.ph||''}
  e.id='f_'+i.id;els[i.id]=e;
  if(i.type==='k'){w.appendChild(e);w.appendChild(l)}else{w.appendChild(l);w.appendChild(e)}
  box.appendChild(w)});
 function vals(){const v={};cfg.inputs.forEach(i=>{const e=els[i.id];v[i.id]=i.type==='n'?(e.value===''?NaN:parseFloat(e.value)):i.type==='k'?e.checked:i.type==='f'?[...e.files]:i.type==='r'?parseFloat(e.value):e.value});return v}
 let busy=false;
 async function go(){if(busy)return;busy=true;try{const r=await run(vals());res.innerHTML='';if(r instanceof Node)res.appendChild(r);else if(Array.isArray(r))r.forEach(x=>res.append(x));else res.innerHTML=r===undefined?'':r}catch(err){res.innerHTML='<span class="bad">تعذر التنفيذ: '+esc(err.message||err)+'</span>'}busy=false;$('#acts').style.display=res.innerText.trim()||res.querySelector('canvas,img')?'block':'none'}
 $('#go').onclick=go;
 if(cfg.live){box.addEventListener('input',()=>go());go()}
 $('#cp').onclick=()=>copyText(res.innerText).then(()=>{$('#cp').textContent='تم النسخ ✓';setTimeout(()=>$('#cp').textContent='نسخ النتيجة',1500)});
 $('#pr').onclick=()=>window.print();
 window.__els=els;
}
