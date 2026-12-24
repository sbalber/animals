'use strict';
const app = document.querySelector('#app');
const back = document.querySelector('#back');
const mute = document.querySelector('#mute');
const status = document.querySelector('#status');
const animals = window.ANIMALS, habitats = window.HABITATS;
let tab = 'video', factIndex = 0, bigText = false, hint = true;
let narration = {}; // text of the speaker buttons on the current screen
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const tile = (route, label, icon) => `<a class="tile tile-${route.split('/')[0]}" href="#${route}"><span class="emoji" aria-hidden="true">${icon}</span><span>${label}</span><span class="tile-arrow" aria-hidden="true">←</span></a>`;
const photo = a => `<img src="${esc(a.image)}" alt="${esc(a.imageAlt)}">`;
const animalTile = (a, origin) => `<a class="tile" href="#animal/${a.id}/${origin}">${photo(a)}${esc(a.name)}</a>`;
const speaker = (id, text, file, label = 'הקראה', note = '') => {
  narration[id] = { text, file, label, note };
  return `<button class="speaker" data-say="${id}" aria-label="${esc(label)}"><span aria-hidden="true">🔊</span></button>`;
};
const callSpeaker = (id, a) => speaker(id, '', a.call.src, a.call.label, a.call.note);
const heading = (title, text) => `<div class="heading"><h1>${title}</h1>${speaker('screen', text)}</div>`;

const TABS = [['video', '🎬 סִרְטוֹנִים'], ['game', '🧩 מִשְׂחָקִים'], ['facts', '💡 הֲיָדַעְתָּ?']];
const panels = {
  video: a => `<h2>${esc(a.video.title)}</h2>` + (a.video.sources
    ? `<video id="film" class="film" controls playsinline preload="metadata" poster="${esc(a.video.poster)}" aria-label="${esc(a.video.title)}">${a.video.sources.map(s => `<source src="${esc(s.src)}" type="${esc(s.type)}">`).join('')}</video><p id="film-note">${esc(a.video.duration)}${a.video.credit ? ' · ' + esc(a.video.credit) : ''}</p>`
    : '<p class="notice">הַסִּרְטוֹן עֲדַיִן בַּהֲכָנָה.</p>'),
  // The note sits under the dots: above them, its growth at the end pushed the album link under the finger.
  game: a => a.dive ? `<div class="heading"><h2>${esc(a.dive.title)}</h2>${speaker('panel', a.dive.say, a.dive.audio)}</div>
    <div class="controls"><button data-act="restart">🔄 מֵהַתְחָלָה</button><span id="puzzle-count" class="count"></span></div>
    <div id="dive" class="dive"></div><p id="puzzle-note" class="puzzle-note" aria-live="polite"></p>` : a.dots ? `<div class="heading"><h2>${esc(a.dots.title)}</h2>${speaker('panel', a.dots.say, a.dots.audio)}</div>
    <div class="controls"><button data-act="help">💡 עֶזְרָה</button><button data-act="restart">🔄 מֵהַתְחָלָה</button><span id="puzzle-count" class="count"></span></div>
    <div id="dots" class="dots"></div><p id="puzzle-note" class="puzzle-note" aria-live="polite"></p>` : `<div class="heading"><h2>${esc(a.puzzle.title)}</h2>${callSpeaker('panel', a)}</div>
    <div class="controls"><button data-act="hint" aria-pressed="${hint}">🖼️ תְּמוּנַת עֵזֶר</button><button data-act="restart">🔄 מֵהַתְחָלָה</button><span id="puzzle-count" class="count"></span></div>
    <p id="puzzle-note" class="puzzle-note" aria-live="polite"></p><div id="puzzle" class="puzzle${hint ? ' with-hint' : ''}"></div>`,
  facts: a => {
    const f = a.facts[factIndex];
    if (!f) return '<p class="notice">הַכַּרְטִיסִים עֲדַיִן בַּהֲכָנָה.</p>';
    return `<div class="heading"><h2>הֲיָדַעְתָּ?</h2>${speaker('panel', f.text, f.audio)}</div><div class="fact"><img src="${esc(f.image)}" alt="${esc(f.imageAlt)}"><p class="reading${bigText ? ' large' : ''}">${esc(f.text)}</p></div>
      <div class="controls fact-controls"><button data-act="prev" ${factIndex ? '' : 'disabled'}>→ הַקּוֹדֵם</button><span class="count">${factIndex + 1} מִתּוֹךְ ${a.facts.length}</span><button data-act="next" ${factIndex < a.facts.length - 1 ? '' : 'disabled'}>הַבָּא ←</button><button data-act="big" aria-pressed="${bigText}" aria-label="הגדלת הטקסט"><span aria-hidden="true">א<b class="big-a">א</b></span></button></div>`;
  }
};

function albumScreen() {
  const slots = animals.map(a => Store.hasSticker(a.id)
    ? `<div class="sticker"><div class="sticker-slot earned">${photo(a)}</div><h2>${esc(a.name)}</h2></div>`
    : `<a class="sticker" href="#animal/${a.id}/gallery"><div class="sticker-slot" aria-hidden="true">🐾</div><h2>${esc(a.name)}</h2><p>${a.dive ? 'עִזְרוּ לַפִּינְגְּוִין לִתְפֹּס דָּגִים' : a.dots ? 'חַבְּרוּ אֶת הַנְּקֻדּוֹת' : 'הַרְכִּיבוּ אֶת הַפָּאזֶל'} וְקַבְּלוּ מַדְבֵּקָה!</p></a>`).join('');
  const any = animals.some(a => Store.hasSticker(a.id));
  return heading('הָאַלְבּוֹם שֶׁלִּי', any ? 'כָּל הַכָּבוֹד! יֵשׁ לָכֶם מַדְבֵּקוֹת בָּאַלְבּוֹם.' : 'כָּאן יוֹפִיעוּ הַמַּדְבֵּקוֹת. שַׂחֲקוּ בַּמִּשְׂחָק שֶׁל כָּל חַיָּה כְּדֵי לְקַבֵּל אוֹתָן.')
    + `<section class="panel album-panel">${slots}${Store.persistent ? '' : '<p class="notice">אי אפשר לשמור מדבקות בדפדפן הזה. הן יופיעו רק עד סגירת הדף.</p>'}</section>`;
}

function render() {
  Voice.stop();
  document.querySelectorAll('.drag-ghost').forEach(g => g.remove());
  narration = {}; status.textContent = '';
  const [page, id, origin] = (location.hash.slice(1) || 'home').split('/');
  const animal = page === 'animal' && animals.find(a => a.id === id);
  const habitat = page === 'habitat' && animals.some(a => a.habitat === id) && habitats.find(h => h.id === id);
  let parent = 'home', html;
  if (page === 'home') html = `<section class="hero"><div>${heading('בּוֹאוּ נְגַלֶּה חַיּוֹת!', 'שָׁלוֹם, חוֹקְרֵי הַחַיּוֹת! אֶפְשָׁר לִבְחֹר חַיָּה, לִבְחֹר סְבִיבַת מִחְיָה, אוֹ לִפְתֹּחַ אֶת אַלְבּוֹם הַמַּדְבֵּקוֹת.')}<p>מַה נִּרְצֶה לְגַלּוֹת הַיּוֹם?</p></div>${photo(animals[0])}</section><div class="tiles">${tile('gallery', 'גָּלֶרְיַת חַיּוֹת', '🐾')}${tile('habitats', 'סְבִיבוֹת מִחְיָה', '🌍')}${tile('album', 'הָאַלְבּוֹם שֶׁלִּי', '📒')}</div>`;
  else if (page === 'gallery') html = `${heading('גָּלֶרְיַת הַחַיּוֹת', 'בַּחֲרוּ חַיָּה כְּדֵי לְהַכִּיר אוֹתָהּ.')}<div class="tiles">${animals.map(a => animalTile(a, 'gallery')).join('')}</div>`;
  else if (page === 'habitats') html = `${heading('אֵיפֹה הַחַיּוֹת גָּרוֹת?', 'אֵיפֹה הַחַיּוֹת גָּרוֹת? בַּחֲרוּ מָקוֹם.')}<div class="tiles">${habitats.map(h => animals.some(a => a.habitat === h.id) ? tile('habitat/' + h.id, h.name, h.icon) : `<div class="tile future"><span class="emoji" aria-hidden="true">${h.icon}</span>${h.name}<small>בְּהֶמְשֵׁךְ</small></div>`).join('')}</div>`;
  else if (habitat) {
    parent = 'habitats';
    html = `<section class="habitat-banner"><span aria-hidden="true">${habitat.icon}</span>${heading(habitat.name, `${habitat.name}. מִי גָּר כָּאן? לַחֲצוּ עַל הַחַיָּה.`)}</section><div class="tiles">${animals.filter(a => a.habitat === id).map(a => animalTile(a, 'habitat')).join('')}</div>`;
  } else if (page === 'album') html = albumScreen();
  else if (animal) {
    parent = origin === 'habitat' ? 'habitat/' + animal.habitat : 'gallery';
    html = `<section class="hero"><div><div class="heading"><h1>${esc(animal.title)}</h1>${callSpeaker('screen', animal)}</div><p>בּוֹאוּ נְגַלֶּה!</p></div>${photo(animal)}</section><div class="tabs" role="group" aria-label="פעילויות">${TABS.map(([k, l]) => `<button data-tab="${k}" aria-pressed="${tab === k}">${l}</button>`).join('')}</div><section class="panel">${panels[tab](animal)}</section>`;
  } else html = '<h1>הָעַמּוּד לֹא נִמְצָא</h1><a class="action" href="#home">חֲזָרָה לַבַּיִת</a>';
  app.innerHTML = html;
  document.title = (app.querySelector('h1')?.textContent || '') + ' | מסע בעולם החיות';
  back.hidden = page === 'home';
  back.onclick = () => { location.hash = parent; };
  if (animal && tab === 'game') (animal.dive ? startDive : animal.dots ? startDots : startPuzzle)(animal);
  const film = app.querySelector('#film');
  if (film) {
    film.muted = Store.muted;
    film.addEventListener('play', () => Voice.stop());
    // With <source> elements a failure is reported on the last one, not on the video itself.
    const failed = () => {
      const n = app.querySelector('#film-note'), link = animal.video.sources[0].src;
      n.className = 'notice'; n.innerHTML = `הסרטון לא נטען. נסו לרענן את הדף, או <a class="film-link" href="${esc(link)}">לפתוח את הסרטון ישירות</a>.`; film.hidden = true;
    };
    film.addEventListener('error', failed);
    film.lastElementChild.addEventListener('error', failed);
  }
}

// Shared ending of all games: the sticker, a way to the album, and a spoken well done.
function celebrate(animal, note, text, audio) {
  const first = Store.addSticker(animal.id);
  note.innerHTML = `<span class="celebrate"><span aria-hidden="true">🎉</span> ${text}</span><a class="action" href="#album">📒 ${first ? 'קִבַּלְתֶּם מַדְבֵּקָה!' : 'לָאַלְבּוֹם שֶׁלִּי'}</a>`;
  Voice.say(text + (first ? ' קִבַּלְתֶּם מַדְבֵּקָה!' : ''), audio);
}

let dots = null;
function startDots(animal) {
  const count = app.querySelector('#puzzle-count'), note = app.querySelector('#puzzle-note');
  dots = Dots.mount(app.querySelector('#dots'), animal.dots, {
    onMessage(joined, total, ok) {
      count.textContent = `✏️ ${joined} מִתּוֹךְ ${total}`;
      note.textContent = ok === null ? 'לַחֲצוּ עַל 1, וְאָז עַל 2, וְכָךְ הָלְאָה.' : ok ? '⭐ יֹפִי!' : `כִּמְעַט! חַפְּשׂוּ אֶת הַמִּסְפָּר ${joined + 1}.`;
    },
    onDone() { celebrate(animal, note, animal.dots.done, animal.dots.doneAudio); }
  });
}

function startDive(animal) {
  const count = app.querySelector('#puzzle-count'), note = app.querySelector('#puzzle-note'), d = animal.dive;
  const show = k => { count.textContent = `🐟 ${k} מִתּוֹךְ ${d.count}`; };
  show(0);
  // The longest message comes first and keeps its room: a note that grows or shrinks makes the page jump and moves the sea under the finger.
  note.textContent = d.say;
  note.style.minHeight = note.offsetHeight + 'px';
  Dive.mount(app.querySelector('#dive'), d, {
    onStart() { Voice.say(d.say, d.audio); },
    onCatch(k) { show(k); note.textContent = d.words[k - 1]; Voice.say(d.words[k - 1], d.wordsAudio.replace('#', k)); },
    onDone() { celebrate(animal, note, d.done, d.doneAudio); }
  });
}

function startPuzzle(animal) {
  const count = app.querySelector('#puzzle-count'), note = app.querySelector('#puzzle-note');
  Puzzle.mount(app.querySelector('#puzzle'), animal.puzzle, {
    onMessage(placed, total, ok) {
      count.textContent = `🧩 ${placed} מִתּוֹךְ ${total}`;
      note.textContent = ok === null ? 'גִּרְרוּ כָּל חֵלֶק לַמָּקוֹם שֶׁלּוֹ.' : ok ? '⭐ יֹפִי!' : 'כִּמְעַט! נַסּוּ מָקוֹם אַחֵר.';
    },
    onDone() { celebrate(animal, note, 'כָּל הַכָּבוֹד! הִשְׁלַמְתֶּם אֶת הַפָּאזֶל!'); }
  });
}

function toggleSpeech(button) {
  const wasPlaying = button.classList.contains('playing');
  Voice.stop();
  if (wasPlaying) return;
  const { text, file, label, note } = narration[button.dataset.say], icon = button.firstElementChild;
  status.textContent = ''; app.querySelector('#film')?.pause();
  status.textContent = note;
  button.classList.add('playing'); button.setAttribute('aria-label', 'עצירה'); icon.textContent = '⏹️';
  Voice.say(text, file, error => {
    button.classList.remove('playing'); button.setAttribute('aria-label', label); icon.textContent = '🔊';
    status.textContent = '';
    if (error === 'muted') status.textContent = '🔇 הַקּוֹל כָּבוּי. לַחֲצוּ עַל הָרַמְקוֹל לְמַעְלָה כְּדֵי לְהַדְלִיק.';
    else if (error === 'no-sound') status.textContent = 'הקול לא נטען. נסו לרענן את הדף.';
    else if (error) status.textContent = 'אין במכשיר הזה קול עברי להקראה.';
  });
}

function showMute() {
  mute.setAttribute('aria-pressed', Store.muted);
  mute.firstElementChild.textContent = Store.muted ? '🔇' : '🔈';
}

app.addEventListener('click', e => {
  const b = e.target.closest('button');
  if (!b) return;
  const refocus = sel => { const t = app.querySelector(sel); if (t) t.focus({ preventScroll: true }); };
  if (b.dataset.say) return toggleSpeech(b);
  if (b.dataset.tab) {
    tab = b.dataset.tab; render(); refocus(`[data-tab="${tab}"]`);
    return app.querySelector('.tabs').scrollIntoView({ block: 'start' });
  }
  const act = b.dataset.act;
  if (act === 'hint') {
    hint = !hint; b.setAttribute('aria-pressed', hint);
    app.querySelector('#puzzle').classList.toggle('with-hint', hint);
  } else if (act === 'help') dots.help();
  else if (act) {
    if (act === 'prev') factIndex--;
    if (act === 'next') factIndex++;
    if (act === 'big') bigText = !bigText;
    render();
    refocus(`[data-act="${act}"]:not(:disabled)`);
    if (act !== 'big' && !app.contains(document.activeElement)) refocus('[data-act="prev"]:not(:disabled),[data-act="next"]:not(:disabled)');
  }
});
mute.addEventListener('click', () => { Store.muted = !Store.muted; if (Store.muted) Voice.stop(); const film = app.querySelector('#film'); if (film) film.muted = Store.muted; status.textContent = ''; showMute(); });
window.addEventListener('hashchange', () => { tab = 'video'; factIndex = 0; render(); app.focus(); });
showMute();
render();
