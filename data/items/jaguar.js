'use strict';
window.ANIMALS.push({
  id: 'jaguar',
  name: 'יָגוּאָר',
  title: 'הַיָּגוּאָר',
  habitat: 'forest',
  image: 'assets/jaguar.svg',
  imageAlt: 'איור של יגואר וגור ביער הגשם',
  call: { src: 'assets/audio/jaguar-hello.m4a', label: 'מי זה? הקראה', note: 'זֶה הַיָּגוּאָר, הֶחָתוּל הַגָּדוֹל שֶׁל אָמֶרִיקָה! בּוֹאוּ נְחַפֵּשׂ אוֹתוֹ בַּיַּעַר!' },
  video: { title: 'הַיָּגוּאָר, הַמֶּלֶךְ הַמְנֻמָּר', duration: 'כִּשְׁתֵּי דַּקּוֹת וָחֵצִי', credit: 'הקריינות נוצרה במחשב',
    sources: [
      { src: 'assets/video/jaguar-film.webm', type: 'video/webm; codecs="vp8, vorbis"' },
      { src: 'assets/video/jaguar-film.mp4', type: 'video/mp4; codecs="vp09.00.31.08, mp4a.40.2"' }
    ],
    poster: 'assets/video/jaguar-film.jpg' },
  pairs: {
    title: 'זוּגוֹת שֶׁל כְּתָמִים',
    icon: '🃏',
    total: 6,
    say: 'הִפְכוּ שְׁנֵי קְלָפִים, וּמִצְאוּ שְׁתֵּי דֻּגְמָאוֹת זֵהוֹת.',
    audio: 'assets/audio/jaguar-pairs.m4a',
    cards: ['jaguar', 'zebra', 'giraffe', 'tiger', 'ladybug', 'peacock'],
    card: 'assets/jaguar-card-#.svg',
    back: 'assets/jaguar-card-back.svg',
    look: 1300, // how long two unlike cards stay open, in milliseconds
    hint: 3,    // misses in a row before the partner of an open card glows
    names: { jaguar: 'כתמי יגואר', zebra: 'פסי זברה', giraffe: 'משבצות ג\'ירפה', tiger: 'פסי טיגריס', ladybug: 'נקודות חיפושית', peacock: 'נוצת טווס' },
    finds: { jaguar: 'אֵלֶּה הַכְּתָמִים שֶׁל הַיָּגוּאָר!', zebra: 'אֵלֶּה הַפַּסִּים שֶׁל הַזֶּבְּרָה!', giraffe: 'אֵלֶּה הַמִּשְׁבְּצוֹת שֶׁל הַגִּ\'ירָפָה!', tiger: 'אֵלֶּה הַפַּסִּים שֶׁל הַטִּיגְרִיס!', ladybug: 'אֵלֶּה הַנְּקֻדּוֹת שֶׁל הַחִפּוּשִׁית!', peacock: 'זֹאת הַנּוֹצָה שֶׁל הַטַּוָּס!' },
    findsAudio: 'assets/audio/jaguar-pair-#.m4a',
    done: 'כָּל הַכָּבוֹד! מְצָאתֶם אֶת כָּל הַזּוּגוֹת!',
    doneAudio: 'assets/audio/jaguar-done.m4a'
  },
  facts: [
    { id: 'jaguar-biggest', image: 'assets/fact-jaguar-biggest.svg', imageAlt: 'יגואר גדול, ולידו חתול בית קטן', audio: 'assets/audio/fact-jaguar-biggest.m4a',
      text: 'הַיָּגוּאָר הוּא הֶחָתוּל הַגָּדוֹל בְּיוֹתֵר בְּאָמֶרִיקָה.' },
    { id: 'jaguar-bridge', image: 'assets/fact-jaguar-bridge.svg', imageAlt: 'מפה להמחשה: חתול גדול עובר על גשר של אדמה מאסיה לאמריקה', audio: 'assets/audio/fact-jaguar-bridge.m4a',
      text: 'הָאָבוֹת שֶׁל הַיָּגוּאָר בָּאוּ מֵאַסְיָה. הֵם עָבְרוּ לְאָמֶרִיקָה עַל גֶּשֶׁר שֶׁל אֲדָמָה.' },
    { id: 'jaguar-spots', image: 'assets/fact-jaguar-spots.svg', imageAlt: 'תקריב של כתמי יגואר, ולידו טביעת אצבע', audio: 'assets/audio/fact-jaguar-spots.m4a',
      text: 'לְכָל יָגוּאָר יֵשׁ כְּתָמִים אֲחֵרִים, רַק שֶׁלּוֹ. כְּמוֹ טְבִיעַת אֶצְבַּע!' },
    { id: 'jaguar-swim', image: 'assets/fact-jaguar-swim.svg', imageAlt: 'יגואר שוחה בנהר, ודגים לפניו', audio: 'assets/audio/fact-jaguar-swim.m4a',
      text: 'הַיָּגוּאָר אוֹהֵב מַיִם. הוּא שׂוֹחֶה מְצֻיָּן, וְתוֹפֵס דָּגִים.' },
    { id: 'jaguar-black', image: 'assets/fact-jaguar-black.svg', imageAlt: 'יגואר שחור, ובאור השמש רואים את הכתמים שלו', audio: 'assets/audio/fact-jaguar-black.m4a',
      text: 'יֵשׁ יָגוּאָרִים שְׁחֹרִים. גַּם לָהֶם יֵשׁ כְּתָמִים, אֲבָל קָשֶׁה לִרְאוֹת אוֹתָם.' },
    { id: 'jaguar-cubs', image: 'assets/fact-jaguar-cubs.svg', imageAlt: 'אימא יגוארית ושני גורים', audio: 'assets/audio/fact-jaguar-cubs.m4a',
      text: 'גּוּרֵי הַיָּגוּאָר נִשְׁאָרִים עִם אִמָּא בְּעֵרֶךְ שָׁנָה וָחֵצִי, וְלוֹמְדִים מִמֶּנָּה לָצוּד.' }
  ]
});
