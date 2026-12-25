'use strict';
const app = document.querySelector('#app');
const back = document.querySelector('#back');
const mute = document.querySelector('#mute');
const status = document.querySelector('#status');
const animals = window.ANIMALS, places = window.PLACES, items = animals.concat(places), trip = window.TRIP;
// The two ways into the content: animals by where they live, and places by continent.
const WORLDS = {
  habitats: { page: 'habitat', groups: window.HABITATS, of: animals, title: 'בַּעֲלֵי הַחַיִּים', text: 'אֵיפֹה הַחַיּוֹת גָּרוֹת? בַּחֲרוּ מָקוֹם.', ask: 'מִי גָּר כָּאן? לַחֲצוּ עַל הַחַיָּה.' },
  countries: { page: 'continent', groups: window.CONTINENTS, of: places, title: 'אֲרָצוֹת', text: 'לְאָן נְטַיֵּל הַיּוֹם? בַּחֲרוּ יַבֶּשֶׁת.', ask: 'מָה נְגַלֶּה כָּאן? לַחֲצוּ עַל הַתְּמוּנָה.' }
};
const inGroup = (w, id) => w.of.filter(a => a[w.page] === id);
// Every item has exactly one of these games; the text invites to it from the album.
const GAMES = {
  puzzle: { start: startPuzzle, invite: 'הַרְכִּיבוּ אֶת הַפָּאזֶל' },
  dots: { start: startDots, invite: 'חַבְּרוּ אֶת הַנְּקֻדּוֹת' },
  dive: { start: startDive, invite: 'עִזְרוּ לַפִּינְגְּוִין לִתְפֹּס דָּגִים' },
  sums: { start: startSums, invite: 'פִּתְרוּ חֲמִשָּׁה תַּרְגִּילִים' },
  build: { start: startBuild, invite: 'בְּנוּ פִּירָמִידָה' },
  brush: { start: startBrush, invite: 'נַקּוּ אֶת הַשִּׁנַּיִם' },
  hop: { start: startHop, invite: 'קִפְצוּ עַל הַצּוּרוֹת' },
  drift: { start: startDrift, invite: 'חַבְּרוּ אֶת הַיַּבָּשׁוֹת' },
  lamp: { start: startGame, invite: 'מִצְאוּ אֶת הַגּוּרִים' },
  maze: { start: startGame, invite: 'עִבְרוּ אֶת הַמָּבוֹךְ' },
  pairs: { start: startGame, invite: 'מִצְאוּ אֶת הַזּוּגוֹת' },
  listen: { start: startGame, invite: 'גַּלּוּ מִי הִשְׁמִיעַ קוֹל' },
  mosaic: { start: startGame, invite: 'הַשְׁלִימוּ אֶת הַפְּסֵיפָס' },
  band: { start: startGame, invite: 'נַגְּנוּ עִם הַלְוִיִּם' }
};
const gameOf = a => Object.keys(GAMES).find(k => a[k]);
let tab = 'video', factIndex = 0, bigText = false, hint = true;
let narration = {}; // text of the speaker buttons on the current screen
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const tile = (route, label, icon, note) => `<a class="tile tile-${route.split('/')[0]}" href="#${route}"><span class="emoji" aria-hidden="true">${icon}</span><span>${label}${note ? `<small>${note}</small>` : ''}</span><span class="tile-arrow" aria-hidden="true">←</span></a>`;
const photo = a => `<img src="${esc(a.image)}" alt="${esc(a.imageAlt)}">`;
const itemTile = a => `<a class="tile" href="#animal/${a.id}">${photo(a)}${esc(a.name)}</a>`;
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
  // The note sits under the board: above it, its growth at the end pushed the album link under the finger.
  game: a => {
    const k = gameOf(a), g = a[k], puzzle = k === 'puzzle', note = '<p id="puzzle-note" class="puzzle-note" aria-live="polite"></p>';
    return `<div class="heading"><h2>${esc(g.title)}</h2>${puzzle ? callSpeaker('panel', a) : speaker('panel', g.say, g.audio)}</div>
    <div class="controls">${puzzle ? `<button data-act="hint" aria-pressed="${hint}">🖼️ תְּמוּנַת עֵזֶר</button>` : k === 'dots' ? '<button data-act="help">💡 עֶזְרָה</button>' : ''}<button data-act="restart">🔄 מֵהַתְחָלָה</button><span id="puzzle-count" class="count"></span></div>
    ${puzzle ? `${note}<div id="puzzle" class="puzzle${hint ? ' with-hint' : ''}"></div>` : `<div id="${k}" class="${k}"></div>${note}`}`;
  },
  facts: a => {
    const f = a.facts[factIndex];
    if (!f) return '<p class="notice">הַכַּרְטִיסִים עֲדַיִן בַּהֲכָנָה.</p>';
    return `<div class="heading"><h2>הֲיָדַעְתָּ?</h2>${speaker('panel', f.text, f.audio)}</div><div class="fact"><img src="${esc(f.image)}" alt="${esc(f.imageAlt)}"><p class="reading${bigText ? ' large' : ''}">${esc(f.text)}</p></div>
      <div class="controls fact-controls"><button data-act="prev" ${factIndex ? '' : 'disabled'}>→ הַקּוֹדֵם</button><span class="count">${factIndex + 1} מִתּוֹךְ ${a.facts.length}</span><button data-act="next" ${factIndex < a.facts.length - 1 ? '' : 'disabled'}>הַבָּא ←</button><button data-act="big" aria-pressed="${bigText}" aria-label="הגדלת הטקסט"><span aria-hidden="true">א<b class="big-a">א</b></span></button></div>`;
  }
};

function albumScreen() {
  const slots = items.concat(trip.sticker).map(a => Store.hasSticker(a.id)
    ? `<div class="sticker"><div class="sticker-slot earned">${photo(a)}</div><h2>${esc(a.name)}</h2></div>`
    : `<a class="sticker" href="#${a === trip.sticker ? 'trip' : 'animal/' + a.id}"><div class="sticker-slot" aria-hidden="true">🐾</div><h2>${esc(a.name)}</h2><p>${a === trip.sticker ? 'טַיְּלוּ בְּכָל הָעוֹלָם' : GAMES[gameOf(a)].invite} וְקַבְּלוּ מַדְבֵּקָה!</p></a>`).join('');
  const any = items.concat(trip.sticker).some(a => Store.hasSticker(a.id));
  return heading('הָאַלְבּוֹם שֶׁלִּי', any ? 'כָּל הַכָּבוֹד! יֵשׁ לָכֶם מַדְבֵּקוֹת בָּאַלְבּוֹם.' : 'כָּאן יוֹפִיעוּ הַמַּדְבֵּקוֹת. שַׂחֲקוּ בַּמִּשְׂחָק שֶׁל כָּל חַיָּה כְּדֵי לְקַבֵּל אוֹתָן.')
    + `<section class="panel album-panel">${slots}${Store.persistent ? '' : '<p class="notice">אי אפשר לשמור מדבקות בדפדפן הזה. הן יופיעו רק עד סגירת הדף.</p>'}</section>`;
}

// The board game of the home screen. Its note keeps the room of the longest line, so the board stays still.
function tripScreen() {
  return `<div class="heading"><h1>הַטִּיּוּל הַגָּדוֹל</h1>${speaker('screen', trip.lines.choose, trip.audio.replace('#', 'choose'))}</div>
    <section class="panel"><div class="controls"><button data-act="restart">🔄 מֵהַתְחָלָה</button></div><div id="trip" class="trip"></div><p id="puzzle-note" class="puzzle-note" aria-live="polite"></p></section>`;
}
function startTrip() {
  const note = app.querySelector('#puzzle-note'), facts = items.flatMap(a => a.facts);
  note.textContent = trip.lines.boom; note.style.minHeight = note.offsetHeight + 'px'; note.textContent = trip.lines.choose;
  Trip.mount(app.querySelector('#trip'), trip, window.TRIP_CUES, {
    // A line that was cut off by a speaker button does not bring the next one with it.
    say(text, file, onend, quiet) { if (!quiet) note.textContent = text; Voice.say(text, file, error => onend && onend(error || (app.querySelector('.playing') ? 'stopped' : undefined))); },
    time: Voice.time,
    fact: id => facts.find(f => f.id === id),
    onWin(text, audio) { celebrate(trip.sticker, note, text, audio); }
  });
}

function render() {
  Voice.stop();
  document.querySelectorAll('.drag-ghost').forEach(g => g.remove());
  narration = {}; status.textContent = '';
  const [route, id] = (location.hash.slice(1) || 'home').split('/');
  const page = route === 'gallery' ? 'habitats' : route; // the gallery of the first versions; old links still work
  const animal = page === 'animal' && items.find(a => a.id === id);
  const world = WORLDS[page], [up, inside] = Object.entries(WORLDS).find(([, w]) => w.page === page) || [];
  const group = inside && inGroup(inside, id).length && inside.groups.find(h => h.id === id);
  let parent = 'home', html;
  if (page === 'home') html = `<section class="hero"><div>${heading('בּוֹאוּ נֵצֵא לְטִיּוּל!', 'שָׁלוֹם, מְטַיְּלִים! אֶפְשָׁר לִפְגֹּשׁ אֶת בַּעֲלֵי הַחַיִּים, לְטַיֵּל בַּאֲרָצוֹת, לְשַׂחֵק בַּטִּיּוּל הַגָּדוֹל, אוֹ לִפְתֹּחַ אֶת אַלְבּוֹם הַמַּדְבֵּקוֹת.')}<p>מַה נִּרְצֶה לְגַלּוֹת הַיּוֹם?</p></div>${photo(animals[0])}</section><div class="tiles">${tile('habitats', 'בַּעֲלֵי הַחַיִּים', '🐾')}${tile('countries', 'אֲרָצוֹת', '🌍')}${tile('album', 'הָאַלְבּוֹם שֶׁלִּי', '📒')}${tile('trip', 'הַטִּיּוּל הַגָּדוֹל', '🎲')}</div>`;
  else if (world) html = `${heading(world.title, world.text)}<div class="tiles">${world.groups.map(h => inGroup(world, h.id).length ? tile(world.page + '/' + h.id, h.name, h.icon) : `<div class="tile future"><span class="emoji" aria-hidden="true">${h.icon}</span>${h.name}<small>בְּהֶמְשֵׁךְ</small></div>`).join('')}</div>`;
  else if (group) {
    parent = up;
    html = `<section class="habitat-banner"><span aria-hidden="true">${group.icon}</span>${heading(group.name, `${group.name}. ${inside.ask}`)}</section><div class="tiles">${inGroup(inside, id).map(itemTile).join('')}</div>`;
  } else if (page === 'album') html = albumScreen();
  else if (page === 'trip') html = tripScreen();
  else if (animal) {
    parent = animal.habitat ? 'habitat/' + animal.habitat : 'continent/' + animal.continent;
    html = `<section class="hero"><div><div class="heading"><h1>${esc(animal.title)}</h1>${callSpeaker('screen', animal)}</div><p>בּוֹאוּ נְגַלֶּה!</p></div>${photo(animal)}</section><div class="tabs" role="group" aria-label="פעילויות">${TABS.map(([k, l]) => `<button data-tab="${k}" aria-pressed="${tab === k}">${l}</button>`).join('')}</div><section class="panel">${panels[tab](animal)}</section>`;
  } else html = '<h1>הָעַמּוּד לֹא נִמְצָא</h1><a class="action" href="#home">חֲזָרָה לַבַּיִת</a>';
  app.innerHTML = html;
  document.title = (app.querySelector('h1')?.textContent || '') + ' | טיול-לי';
  back.hidden = page === 'home';
  back.onclick = () => { location.hash = parent; };
  if (page === 'trip') startTrip();
  if (animal && tab === 'game') GAMES[gameOf(animal)].start(animal);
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

// The games of 1.3 share one start. Each script gives window.Lamp, window.Maze and so on, with mount(root, cfg, ui).
function startGame(item) {
  const k = gameOf(item), g = item[k], count = app.querySelector('#puzzle-count'), note = app.querySelector('#puzzle-note');
  let spoken = 0; // counts what was said, so a line that was cut off does not bring the next one with it
  const ui = {
    // How far the child is: k of n.
    show(done, n = g.total) { count.textContent = `${g.icon} ${done} מִתּוֹךְ ${n}`; },
    note(text) { note.textContent = text; },
    // Writes a line under the board and says it. `then` runs after it was heard to its end, or at once when the sound is off; never when something else was pressed meanwhile.
    say(text, file, then) { note.textContent = text; ui.sound(file, then, text); },
    // Plays a recording without writing anything. `text` is for the device's voice if the file fails.
    sound(file, then, text = '') { const mine = ++spoken; Voice.say(text, file, () => { if (mine === spoken && then && note.isConnected && !app.querySelector('.playing')) then(); }); },
    quiet() { spoken++; Voice.stop(); },
    done() { spoken++; celebrate(item, note, g.done, g.doneAudio); }
  };
  ui.show(0);
  // Room for the longest message, the ending with its album link too, so the board never moves under the finger.
  note.innerHTML = `<span class="celebrate">🎉 ${g.done}</span><a class="action">📒 קִבַּלְתֶּם מַדְבֵּקָה!</a>`;
  const room = note.offsetHeight;
  note.textContent = g.say;
  note.style.minHeight = Math.max(room, note.offsetHeight) + 'px';
  window[k[0].toUpperCase() + k.slice(1)].mount(app.querySelector('#' + k), g, ui);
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

function startBuild(item) {
  const count = app.querySelector('#puzzle-count'), note = app.querySelector('#puzzle-note'), b = item.build;
  const show = k => { count.textContent = `🧱 ${k} מִתּוֹךְ ${b.signs.length}`; };
  show(0);
  // The longest message keeps its room, so the board stays still during play.
  note.textContent = b.say;
  note.style.minHeight = note.offsetHeight + 'px';
  Build.mount(app.querySelector('#build'), b, {
    onLay(k) { show(k); note.textContent = '⭐ יֹפִי!'; },
    onHint() { note.textContent = b.hint; Voice.say(b.hint, b.hintAudio); },
    onDone() { celebrate(item, note, b.done, b.doneAudio); }
  });
}

function startBrush(animal) {
  const count = app.querySelector('#puzzle-count'), note = app.querySelector('#puzzle-note'), b = animal.brush, n = b.words.length + 1;
  const show = k => { count.textContent = `🦷 ${k} מִתּוֹךְ ${n}`; };
  show(0);
  note.textContent = b.say;
  note.style.minHeight = note.offsetHeight + 'px';
  Brush.mount(app.querySelector('#brush'), b, {
    onStart() { Voice.say(b.say, b.audio); },
    onClean(k) { show(k); note.textContent = b.words[k - 1]; Voice.say(b.words[k - 1], b.wordsAudio.replace('#', k)); },
    onDone() { show(n); celebrate(animal, note, b.done, b.doneAudio); }
  });
}
function startDrift(item) {
  const count = app.querySelector('#puzzle-count'), note = app.querySelector('#puzzle-note'), d = item.drift;
  const show = (k, n) => { count.textContent = `🌍 ${k} מִתּוֹךְ ${n}`; };
  show(0, Object.keys(d.pieces).length);
  // The final message is the longest. It keeps its room from the start, so the board stays still during play.
  note.innerHTML = `<span class="celebrate">🎉 ${d.done}</span><a class="action" href="#album">📒 קִבַּלְתֶּם מַדְבֵּקָה!</a>`;
  note.style.minHeight = note.offsetHeight + 'px';
  note.textContent = d.say;
  Drift.mount(app.querySelector('#drift'), d, {
    onLay(name, k, n) { show(k, n); note.textContent = '⭐ ' + d.pieces[name].text; Voice.say(d.pieces[name].text, d.pieces[name].audio); },
    onHint() { note.textContent = d.hint; Voice.say(d.hint, d.hintAudio); },
    onDone() { celebrate(item, note, d.done, d.doneAudio); }
  });
}

function startSums(animal) {
  const count = app.querySelector('#puzzle-count'), note = app.querySelector('#puzzle-note'), s = animal.sums, n = s.tasks.length;
  const stars = k => { count.className = 'count stars'; count.setAttribute('role', 'img'); count.setAttribute('aria-label', `${k} כוכבים מתוך ${n}`); count.innerHTML = Array.from({ length: n }, (_, i) => `<i${i < k ? ' class="earned"' : ''}>⭐</i>`).join(''); };
  const ask = i => { note.textContent = s.asks[i]; Voice.say(s.asks[i], s.asksAudio.replace('#', i + 1)); };
  stars(0);
  note.textContent = s.say;
  note.style.minHeight = note.offsetHeight + 'px';
  Sums.mount(app.querySelector('#sums'), s, {
    // The first sum is read after the instructions, unless something else was pressed meanwhile.
    onStart() { note.textContent = s.asks[0]; Voice.say(s.say, s.audio, error => { if (!error && note.isConnected && note.textContent === s.asks[0] && !app.querySelector('.playing')) ask(0); }); },
    onAsk: ask,
    onMiss() { note.textContent = s.miss; Voice.say(s.miss, s.missAudio); },
    onRight(i) { stars(i + 1); if (i < n - 1) { note.textContent = '⭐ ' + s.rights[i]; Voice.say(s.rights[i], s.rightsAudio.replace('#', i + 1)); } },
    onDone() { celebrate(animal, note, s.done, s.doneAudio); }
  });
}

function startHop(animal) {
  const count = app.querySelector('#puzzle-count'), note = app.querySelector('#puzzle-note'), h = animal.hop;
  const show = k => { count.textContent = `🦘 ${k} מִתּוֹךְ ${h.turns}`; };
  let spoken = 0; // counts what was said, so a line that was cut off does not bring the next one with it
  const ask = (turn, shape) => { spoken++; note.textContent = h.asks[shape]; Voice.say(h.asks[shape], h.asksAudio.replace('#', shape)); };
  // Says a line and then asks for the shape, unless something else was pressed meanwhile.
  const thenAsk = (text, file, shape) => { const mine = ++spoken; Voice.say(text, file, error => { if (!error) setTimeout(() => { if (mine === spoken && note.isConnected && !app.querySelector('.playing')) ask(0, shape); }, 200); }); };
  show(0);
  // Room for the longest message, the ending with its album link too, so the stones never move under the finger.
  note.innerHTML = `<span class="celebrate">🎉 ${h.done}</span><a class="action">📒 קִבַּלְתֶּם מַדְבֵּקָה!</a>`;
  const room = note.offsetHeight;
  note.textContent = h.say;
  note.style.minHeight = Math.max(room, note.offsetHeight) + 'px';
  Hop.mount(app.querySelector('#hop'), h, {
    onStart(shape) { note.textContent = h.asks[shape]; thenAsk(h.say, h.audio, shape); },
    onAsk: ask,
    onMiss(turn, shape) { note.textContent = h.miss; thenAsk(h.miss, h.missAudio, shape); },
    onRight(k) { spoken++; Voice.stop(); show(k); note.textContent = '⭐ יֹפִי!'; },
    onDone() { celebrate(animal, note, h.done, h.doneAudio); }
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
