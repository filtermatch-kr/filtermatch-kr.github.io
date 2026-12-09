// 필터맞춤 검색·교체일 계산 (data.js의 FM_DATA, FM_SRC 사용)
{
const kind=document.body.dataset.kind||'공기청정기';
const D=(window.FM_DATA||[]).filter(d=>(d.k||'공기청정기')===kind),S=window.FM_SRC||{};
const page=document.body.dataset.brand||'';
const esc=s=>String(s).replace(/[&<>"']/g,ch=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));
const norm=s=>s.toLowerCase().replace(/[\s\-\/()˚㎡·]/g,'');
const buy=d=>d.l||'https://www.coupang.com/np/search?q='+encodeURIComponent(d.c);
let brand=page||'전체',query='';
const chips=document.getElementById('chips');
if(chips&&!page){
  const brands=['전체',...new Set(D.map(d=>d.b))];
  chips.innerHTML=brands.map(b=>`<button type="button" aria-pressed="${b==='전체'}" data-b="${esc(b)}">${esc(b)}</button>`).join('');
  chips.addEventListener('click',e=>{const t=e.target.closest('button');if(!t)return;brand=t.dataset.b;for(const x of chips.children)x.setAttribute('aria-pressed',x===t);render()});
}
const rt=document.getElementById('rt'),cnt=document.getElementById('cnt'),res=document.getElementById('res');
const base=page?page+' '+kind+' 필터':kind+' 필터 전체';
function render(){
  const q=norm(query);
  const list=D.map((d,i)=>({...d,i})).filter(d=>(brand==='전체'||d.b===brand)&&(!q||norm(d.b+d.m+d.c+d.n).includes(q)));
  rt.textContent=query?`"${query}" 검색 결과`:(brand==='전체'?base:brand+' '+kind+' 필터');
  cnt.textContent=list.length+'건';
  res.innerHTML=list.length?list.map(d=>{const s=S[d.s];return `<article class="lab">
    <div class="b">${esc(d.b)}</div><h3 class="m">${esc(d.m)}</h3>
    <div class="code"><small>필터 코드</small>${esc(d.c)}</div>
    <span class="tag ${d.t}">${d.t==='o'?'제조사 필터 코드':'호환 필터'}</span>
    <div class="n">${esc(d.n)}</div>
    ${s?`<div class="src">출처: <a href="${esc(s.u)}" rel="nofollow noopener">${esc(s.n)}</a></div>`:''}
    <div class="acts"><a href="${esc(buy(d))}" rel="nofollow sponsored noopener">쿠팡에서 보기</a><button type="button" data-i="${d.i}">교체일 계산</button></div>
  </article>`}).join(''):`<div class="empty">찾는 제품이 아직 없습니다. 시리즈명 일부(예: 블루스카이, 제로, 퓨리케어)나 본체 라벨의 필터 코드로 다시 검색해 보세요.</div>`;
}
document.getElementById('f').addEventListener('submit',e=>{e.preventDefault();query=document.getElementById('q').value.trim();render()});
document.getElementById('q').addEventListener('input',e=>{query=e.target.value.trim();render()});
const sel=document.getElementById('sel'),last=document.getElementById('last'),per=document.getElementById('per');
const opts=D.map((d,i)=>({d,i})).filter(o=>!page||o.d.b===page);
sel.innerHTML=opts.map(({d,i})=>`<option value="${i}">${esc(d.b+' '+d.m+' · '+d.c)}</option>`).join('');
res.addEventListener('click',e=>{const t=e.target.closest('button[data-i]');if(!t)return;sel.value=t.dataset.i;calc();document.getElementById('cycle').scrollIntoView({behavior:'smooth'});last.focus({preventScroll:true})});
const pad=n=>String(n).padStart(2,'0');
function calc(){
  const nx=document.getElementById('next'),dl=document.getElementById('dleft');
  try{localStorage.setItem('fm_cycle',JSON.stringify({s:sel.value,l:last.value,p:per.value}))}catch(e){}
  if(!last.value){nx.innerHTML='<small>다음 교체 예정일</small>날짜를 입력하세요';dl.textContent='';return}
  const [y,m,d]=last.value.split('-').map(Number);
  const n=new Date(y,m-1+Number(per.value),d);
  nx.innerHTML=`<small>다음 교체 예정일</small>${n.getFullYear()}.${pad(n.getMonth()+1)}.${pad(n.getDate())}`;
  const t=new Date();t.setHours(0,0,0,0);
  const days=Math.round((n-t)/864e5);
  dl.textContent=days>0?`오늘부터 ${days}일 남았습니다.`:days===0?'오늘이 교체일입니다.':`교체일이 ${-days}일 지났습니다.`;
}
[sel,last,per].forEach(x=>x.addEventListener('change',calc));
try{const s=JSON.parse(localStorage.getItem('fm_cycle')||'null');if(s){if([...sel.options].some(o=>o.value===s.s))sel.value=s.s;last.value=s.l;per.value=s.p}}catch(e){}
render();calc();
}
