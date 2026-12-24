'use strict';
// Stickers and the mute setting, kept in this browser only. Falls back to memory when storage is blocked.
window.Store = (() => {
  const KEY = 'animals-app-v1';
  let data = { stickers: {}, muted: false }, persistent = true;
  try {
    const saved = JSON.parse(localStorage.getItem(KEY) || 'null');
    if (saved && typeof saved === 'object') {
      if (saved.stickers && typeof saved.stickers === 'object') data.stickers = saved.stickers;
      data.muted = saved.muted === true;
    }
  } catch (e) { /* unreadable or blocked: start clean, save() finds out which */ }
  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(data)); persistent = true; }
    catch (e) { persistent = false; }
  }
  save();
  return {
    get persistent() { return persistent; },
    get muted() { return data.muted; },
    set muted(v) { data.muted = !!v; save(); },
    hasSticker: id => data.stickers[id] === true,
    // Returns true only the first time, so a sticker is celebrated once.
    addSticker(id) { if (data.stickers[id] === true) return false; data.stickers[id] = true; save(); return true; }
  };
})();
