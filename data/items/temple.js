'use strict';
window.PLACES.push({
  id: 'temple',
  name: 'בֵּית הַמִּקְדָּשׁ',
  title: 'בֵּית הַמִּקְדָּשׁ',
  continent: 'asia',
  image: 'assets/temple.svg',
  imageAlt: 'ציור להמחשה של בית המקדש בירושלים',
  call: { src: 'assets/audio/temple-hello.m4a', label: 'מה זה? הקראה', note: 'זֶה בֵּית הַמִּקְדָּשׁ בִּירוּשָׁלַיִם, לִפְנֵי אַלְפַּיִם שָׁנָה. בּוֹאוּ נַעֲלֶה אֵלָיו!' },
  video: { title: 'עוֹלִים לִירוּשָׁלַיִם', duration: 'כִּשְׁתֵּי דַּקּוֹת וָחֵצִי', credit: 'הקריינות נוצרה במחשב',
    sources: [
      { src: 'assets/video/temple-film-3.webm', type: 'video/webm; codecs="vp8, vorbis"' },
      { src: 'assets/video/temple-film-3.mp4', type: 'video/mp4; codecs="vp09.00.31.08, mp4a.40.2"' }
    ],
    poster: 'assets/video/temple-film.jpg' },
  band: {
    title: 'תִּזְמֹרֶת הַלְוִיִּם',
    icon: '🎵',
    total: 4,
    say: 'הַקְשִׁיבוּ לַמַּנְגִּינָה, וְנַגְּנוּ אוֹתָהּ אַחֲרֵי הַלְוִיִּם.',
    audio: 'assets/audio/temple-band.m4a',
    tools: ['harp', 'lyre', 'cymbals', 'trumpet'],
    names: { harp: 'נבל', lyre: 'כינור', cymbals: 'מצלתיים', trumpet: 'חצוצרה' },
    image: 'assets/temple-tool-#.svg',
    play: 'assets/temple-tool-#-play.svg',
    stage: 'assets/temple-stage.svg',
    step: 720,
    notes: 'assets/audio/temple-note-#.m4a',
    madeNote: 'צְלִילִים לְהַמְחָשָׁה',
    turn: 'וְעַכְשָׁו, אַתֶּם מְנַגְּנִים!',
    turnAudio: 'assets/audio/temple-turn.m4a',
    miss: 'כִּמְעַט! הַקְשִׁיבוּ שׁוּב.',
    missAudio: 'assets/audio/temple-miss.m4a',
    more: 'יָפֶה מְאוֹד! עוֹד צְלִיל אֶחָד.',
    moreAudio: 'assets/audio/temple-more.m4a',
    done: 'כָּל הַכָּבוֹד! נִגַּנְתֶּם עִם הַלְוִיִּם!',
    doneAudio: 'assets/audio/temple-done.m4a'
  },
  facts: [
    { id: 'temple-first', image: 'assets/fact-temple-first.svg', imageAlt: 'ספר פתוח, ומעליו ציור להמחשה של שלמה המלך ובית המקדש הראשון', audio: 'assets/audio/fact-temple-first.m4a',
      text: 'בַּתָּנָ"ךְ כָּתוּב, שֶׁשְּׁלֹמֹה הַמֶּלֶךְ בָּנָה בִּירוּשָׁלַיִם אֶת בֵּית הַמִּקְדָּשׁ הָרִאשׁוֹן.' },
    { id: 'temple-herod', image: 'assets/fact-temple-herod.svg', imageAlt: 'בנאים ליד קיר של אבנים ענקיות, ומעליו בית המקדש', audio: 'assets/audio/fact-temple-herod.m4a',
      text: 'הַמֶּלֶךְ הוֹרְדוֹס הִגְדִּיל אֶת בֵּית הַמִּקְדָּשׁ הַשֵּׁנִי, וְהִקִּיף אוֹתוֹ בְּקִירוֹת עֲנָקִיִּים.' },
    { id: 'temple-trip', image: 'assets/fact-temple-trip.svg', imageAlt: 'משפחות עם חמור עולות בדרך לירושלים', audio: 'assets/audio/fact-temple-trip.m4a',
      text: 'שָׁלוֹשׁ פְּעָמִים בַּשָּׁנָה עָלוּ אֲנָשִׁים לִירוּשָׁלַיִם: בְּפֶסַח, בְּשָׁבוּעוֹת וּבְסֻכּוֹת.' },
    { id: 'temple-music', image: 'assets/fact-temple-music.svg', imageAlt: 'לוויים מנגנים בנבל, בכינור ובמצלתיים', audio: 'assets/audio/fact-temple-music.m4a',
      text: 'בְּבֵית הַמִּקְדָּשׁ הַלְוִיִּם שָׁרוּ, וְנִגְּנוּ בִּנְבָלִים וּבְכִנּוֹרוֹת.' },
    { id: 'temple-menorah', image: 'assets/fact-temple-menorah.svg', imageAlt: 'מנורת זהב עם שבעה קנים דולקים', audio: 'assets/audio/fact-temple-menorah.m4a',
      text: 'בַּמְּנוֹרָה שֶׁל בֵּית הַמִּקְדָּשׁ הָיוּ שִׁבְעָה קָנִים. הַיּוֹם הִיא הַסֵּמֶל שֶׁל מְדִינַת יִשְׂרָאֵל.' },
    { id: 'temple-wall', image: 'assets/fact-temple-wall.svg', imageAlt: 'הכותל המערבי, ויונה על אבן', audio: 'assets/audio/fact-temple-wall.m4a',
      text: 'הַכֹּתֶל הַמַּעֲרָבִי הוּא חֵלֶק מֵהַקִּיר הַגָּדוֹל שֶׁהִקִּיף אֶת הַר הַבַּיִת.' }
  ]
});
