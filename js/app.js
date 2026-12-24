'use strict';
const app=document.querySelector('#app');
const back=document.querySelector('#back');
const animals=window.ANIMALS, habitats=window.HABITATS;
let tab='video',difficulty=12;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const tile=(route,label,icon)=>`<a class="tile tile-${route.split('/')[0]}" href="#${route}"><span class="emoji" aria-hidden="true">${icon}</span><span>${label}</span><span class="tile-arrow" aria-hidden="true">←</span></a>`;
const photo=a=>`<img src="${esc(a.image)}" alt="${esc(a.imageAlt)}">`;
const animalTile=(a,origin)=>`<a class="tile" href="#animal/${a.id}/${origin}">${photo(a)}${esc(a.name)}<small>אִיּוּר זְמַנִּי</small></a>`;
function render(){
 const [page,id,origin]=(location.hash.slice(1)||'home').split('/');
 let parent='home', html='';
 if(page==='home') html=`<section class="hero"><div><h1>בּוֹאוּ נְגַלֶּה חַיּוֹת!</h1><p>מַה נִּרְצֶה לְגַלּוֹת הַיּוֹם?</p></div>${photo(animals[0])}</section><div class="tiles">${tile('gallery','גָּלֶרְיַת חַיּוֹת','🐾')}${tile('habitats','סְבִיבוֹת מִחְיָה','🌍')}${tile('album','הָאַלְבּוֹם שֶׁלִּי','📒')}</div>`;
 else if(page==='gallery') html=`<h1>גָּלֶרְיַת הַחַיּוֹת</h1><div class="tiles">${animals.map(a=>animalTile(a,'gallery')).join('')}</div>`;
 else if(page==='habitats') html=`<h1>אֵיפֹה הַחַיּוֹת גָּרוֹת?</h1><div class="tiles">${habitats.map(h=>animals.some(a=>a.habitat===h.id)?tile('habitat/'+h.id,h.name,h.icon):`<div class="tile future"><span class="emoji">${h.icon}</span>${h.name}<small>בְּהֶמְשֵׁךְ</small></div>`).join('')}</div>`;
 else if(page==='habitat'&&animals.some(a=>a.habitat===id)){parent='habitats';html=`<section class="habitat-banner"><span aria-hidden="true">🏜️</span><h1>${habitats.find(h=>h.id===id).name}</h1></section><div class="tiles">${animals.filter(a=>a.habitat===id).map(a=>animalTile(a,'habitat')).join('')}</div>`;}
 else if(page==='album')html='<h1>הָאַלְבּוֹם שֶׁלִּי</h1><section class="panel album-panel"><div class="sticker-slot" aria-hidden="true">🐾</div><h2>גָּמָל</h2><p>כָּאן תִּהְיֶה הַמַּדְבֵּקָה הָרִאשׁוֹנָה!</p><p class="notice">האלבום והשמירה עדיין בפיתוח.</p></section>';
 else if(page==='animal'&&animals.some(a=>a.id===id)){
 const a=animals.find(a=>a.id===id);parent=origin==='habitat'?'habitat/'+a.habitat:'gallery';
 html=`<section class="hero"><div><h1>${esc(a.title)}</h1><p>בּוֹאוּ נְגַלֶּה!</p><small>אִיּוּר זְמַנִּי</small></div>${photo(a)}</section><div class="tabs" aria-label="פעילויות">${[['video','🎬 סִרְטוֹנִים'],['game','🧩 מִשְׂחָקִים'],['facts','💡 הֲיָדַעְתָּ?']].map(([k,l])=>`<button data-tab="${k}" aria-pressed="${tab===k}">${l}</button>`).join('')}</div><section class="panel">`;
 if(tab==='video')html+=`<div class="activity-icon" aria-hidden="true">🎬</div><h2>${esc(a.video.title)}</h2><p>${esc(a.video.duration)}</p><p class="notice">הסרטון עדיין בהכנה.</p>`;
 if(tab==='game')html+=`<div class="activity-icon" aria-hidden="true">🧩</div><h2>פָּאזֶל הַגָּמָל</h2><div class="controls">${a.puzzle.levels.map(n=>`<button data-level="${n}" aria-pressed="${difficulty===n}">${n===12?'בֵּינוֹנִי':'קָשֶׁה'} · ${n}</button>`).join('')}</div><p class="notice">נבחרו ${difficulty} חלקים. מנוע הפאזל עדיין בפיתוח.</p>`;
 if(tab==='facts')html+='<div class="activity-icon" aria-hidden="true">💡</div><h2>הֲיָדַעְתָּ?</h2><p class="notice">כרטיסי העובדות וההקראה יתווספו לאחר אימות התוכן.</p>';
 html+='</section>';
 }else{html='<h1>העמוד לא נמצא</h1><a class="action" href="#home">חזרה לבית</a>';}
 app.innerHTML=html;document.title=(app.querySelector('h1')?.textContent||'')+' | מסע בעולם החיות';back.hidden=page==='home';back.onclick=()=>{location.hash=parent};
}
app.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.tab){tab=b.dataset.tab;render();app.querySelector(`[data-tab="${tab}"]`).focus()}if(b.dataset.level){difficulty=Number(b.dataset.level);render();app.querySelector(`[data-level="${difficulty}"]`).focus()}});
window.addEventListener('hashchange',()=>{tab='video';difficulty=12;render();app.focus()});render();
