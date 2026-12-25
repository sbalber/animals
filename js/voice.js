'use strict';
// Narration: a recorded file when one is given, otherwise the device's Hebrew voice. Only ever called from a user action.
window.Voice = (() => {
  const synth = window.speechSynthesis;
  let current = null, player = null;
  const hebrew = () => {
    const he = synth.getVoices().filter(v => /^(he|iw)\b/i.test(v.lang));
    return he.find(v => v.localService) || he[0];
  };
  // Some browsers fill the voice list late, so ask for it early.
  if (synth) synth.getVoices();
  function finish(job, error) {
    if (current !== job) return;
    current = null;
    clearTimeout(job.timer);
    if (job.onend) job.onend(error);
  }
  function stop() {
    const job = current;
    if (!job) return;
    if (job.audio) job.audio.pause();
    else if (synth) synth.cancel();
    finish(job);
  }
  function speak(job, text) {
    if (!text) return finish(job, 'no-sound');
    if (!synth || !window.SpeechSynthesisUtterance) return finish(job, 'no-voice');
    const voice = hebrew();
    if (!voice && synth.getVoices().length) return finish(job, 'no-voice');
    const u = new SpeechSynthesisUtterance(text);
    u.lang = 'he-IL'; u.rate = 0.85;
    if (voice) u.voice = voice;
    u.onstart = () => clearTimeout(job.timer);
    u.onend = () => finish(job);
    u.onerror = () => finish(job, 'no-voice');
    job.utterance = u; // keeps it alive: some browsers drop events of collected utterances
    job.timer = setTimeout(() => { if (current === job) { synth.cancel(); finish(job, 'no-voice'); } }, 4000);
    synth.speak(u);
  }
  function say(text, file, onend) {
    stop();
    if (window.Store.muted) { if (onend) onend('muted'); return; }
    const job = current = { onend };
    if (!file) return speak(job, text);
    // One player for everything: iPhones let a sound start without a press only on a player that a press has already used.
    player = player || new Audio();
    player.src = file;
    job.audio = player;
    const fallback = () => { if (current === job && job.audio) { job.audio = null; speak(job, text); } };
    job.audio.onended = () => finish(job);
    job.audio.onerror = fallback;
    job.audio.play().catch(fallback);
  }
  // The place in the recording that plays now, in seconds; -1 when none does.
  const time = () => current && current.audio ? current.audio.currentTime : -1;
  return { say, stop, time };
})();
