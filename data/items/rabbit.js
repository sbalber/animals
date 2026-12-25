'use strict';
window.ANIMALS.push({
  id: 'rabbit',
  name: 'אַרְנָבוֹן',
  title: 'הָאַרְנָבוֹן',
  habitat: 'field',
  image: 'assets/rabbit.svg',
  imageAlt: 'איור של ארנבון עם אוזניים ארוכות בשדה',
  call: { src: 'assets/audio/rabbit-hello.m4a', label: 'מי זה? הקראה', note: 'זֶה הָאַרְנָבוֹן, עִם הָאָזְנַיִם הָאֲרֻכּוֹת! בּוֹאוּ נִקְפֹּץ אִתּוֹ בַּשָּׂדֶה!' },
  video: { title: 'הָאַרְנָבוֹן עִם הָאָזְנַיִם הַגְּדוֹלוֹת', duration: 'כִּשְׁתֵּי דַּקּוֹת וָחֵצִי', credit: 'הקריינות נוצרה במחשב',
    sources: [
      { src: 'assets/video/rabbit-film.webm', type: 'video/webm; codecs="vp8, vorbis"' },
      { src: 'assets/video/rabbit-film.mp4', type: 'video/mp4; codecs="vp09.00.31.08, mp4a.40.2"' }
    ],
    poster: 'assets/video/rabbit-film.jpg' },
  listen: {
    title: 'אָזְנַיִם גְּדוֹלוֹת',
    icon: '👂',
    total: 6,
    say: 'הָאַרְנָבוֹן שׁוֹמֵעַ מַשֶּׁהוּ! לַחֲצוּ עַל הָאָזְנַיִם, הַקְשִׁיבוּ, וּבַחֲרוּ: מִי זֶה?',
    audio: 'assets/audio/rabbit-listen.m4a',
    field: 'assets/rabbit-field.svg', body: 'assets/rabbit-body.svg', ear: 'assets/rabbit-ear.svg',
    who: ['camel', 'whale', 'penguin', 'bear', 'hippo', 'rabbit'],
    thump: 'assets/audio/rabbit-thump.m4a',
    made: ['camel', 'hippo', 'rabbit'],
    madeNote: 'קוֹל לְהַמְחָשָׁה',
    rights: { camel: 'נָכוֹן! זֶה הַגָּמָל!', whale: 'נָכוֹן! זֶה הַלִּוְיָתָן!', penguin: 'נָכוֹן! זֶה הַפִּינְגְּוִין!', bear: 'נָכוֹן! זֶה הַדֹּב!', hippo: 'נָכוֹן! זֶה הַהִיפּוֹפּוֹטָם!', rabbit: 'נָכוֹן! זֶה הָאַרְנָבוֹן!' },
    rightsAudio: 'assets/audio/rabbit-right-#.m4a',
    miss: 'הַקְשִׁיבוּ שׁוּב, וְנַסּוּ עוֹד פַּעַם.',
    missAudio: 'assets/audio/rabbit-miss.m4a',
    done: 'כָּל הַכָּבוֹד! יֵשׁ לָכֶם אָזְנַיִם שֶׁל אַרְנָבוֹן!',
    doneAudio: 'assets/audio/rabbit-done.m4a'
  },
  facts: [
    { id: 'rabbit-old', image: 'assets/fact-rabbit-old.svg', imageAlt: 'ציור להמחשה של גומפוס, חיה קדומה קטנה עם זנב ורגליים ארוכות', audio: 'assets/audio/fact-rabbit-old.m4a',
      text: 'לִפְנֵי חֲמִשִּׁים וַחֲמִשָּׁה מִילְיוֹן שָׁנָה חַי בְּמוֹנְגּוֹלְיָה קָרוֹב קָדוּם שֶׁל הָאַרְנָבוֹן. כַּנִּרְאֶה גַּם הוּא קָפַץ!' },
    { id: 'rabbit-teeth', image: 'assets/fact-rabbit-teeth.svg', imageAlt: 'תקריב של שיני ארנבון, ומאחוריהן עוד שתי שיניים קטנות', audio: 'assets/audio/fact-rabbit-teeth.m4a',
      text: 'הָאַרְנָבוֹן הוּא לֹא מְכַרְסֵם. מֵאֲחוֹרֵי הַשִּׁנַּיִם הַקִּדְמִיּוֹת שֶׁלּוֹ יֵשׁ עוֹד שְׁתֵּי שִׁנַּיִם קְטַנּוֹת.' },
    { id: 'rabbit-grow', image: 'assets/fact-rabbit-grow.svg', imageAlt: 'ארנבון לועס עשב', audio: 'assets/audio/fact-rabbit-grow.m4a',
      text: 'הַשִּׁנַּיִם שֶׁל הָאַרְנָבוֹן גְּדֵלוֹת כָּל הַחַיִּים.' },
    { id: 'rabbit-city', image: 'assets/fact-rabbit-city.svg', imageAlt: 'חתך של מחילות עם חדרים ויציאות, וארנבונים בתוכן', audio: 'assets/audio/fact-rabbit-city.m4a',
      text: 'הָאַרְנָבוֹנִים גָּרִים בְּיַחַד בִּמְחִלּוֹת, עִם הַרְבֵּה חֲדָרִים וִיצִיאוֹת.' },
    { id: 'rabbit-thump', image: 'assets/fact-rabbit-thump.svg', imageAlt: 'ארנבון דופק ברגל, ושועל מציץ מרחוק', audio: 'assets/audio/fact-rabbit-thump.m4a',
      text: 'כְּשֶׁיֵּשׁ סַכָּנָה, הָאַרְנָבוֹן דּוֹפֵק בָּרֶגֶל עַל הָאֲדָמָה, וּמַזְהִיר אֶת כֻּלָּם.' },
    { id: 'rabbit-kits', image: 'assets/fact-rabbit-kits.svg', imageAlt: 'קן רך, ובו גורי ארנבון בלי פרווה ובעיניים עצומות', audio: 'assets/audio/fact-rabbit-kits.m4a',
      text: 'גּוּרֵי הָאַרְנָבוֹן נוֹלָדִים בְּלִי פַּרְוָה, וּבְעֵינַיִם עֲצוּמוֹת.' }
  ]
});
