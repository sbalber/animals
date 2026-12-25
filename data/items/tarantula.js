'use strict';
window.ANIMALS.push({
  id: 'tarantula',
  name: 'טָרַנְטוּלָה',
  title: 'הַטָּרַנְטוּלָה',
  habitat: 'forest',
  image: 'assets/tarantula.svg',
  imageAlt: 'איור של טרנטולה שעירה וחמודה ליד המחילה שלה',
  call: { src: 'assets/audio/tarantula-hello.m4a', label: 'מי זאת? הקראה', note: 'זֹאת הַטָּרַנְטוּלָה, עַכָּבִישָׁה גְּדוֹלָה וַעֲדִינָה! בּוֹאוּ נָצִיץ לַמְּחִלָּה שֶׁלָּהּ!' },
  video: { title: 'טָרַנְטוּלָה, הָעֲנָקִית הָעֲדִינָה', duration: 'כִּשְׁתֵּי דַּקּוֹת וָחֵצִי', credit: 'הקריינות נוצרה במחשב',
    sources: [
      { src: 'assets/video/tarantula-film.webm', type: 'video/webm; codecs="vp8, vorbis"' },
      { src: 'assets/video/tarantula-film.mp4', type: 'video/mp4; codecs="vp09.00.31.08, mp4a.40.2"' }
    ],
    poster: 'assets/video/tarantula-film.jpg' },
  maze: {
    title: 'הַמָּבוֹךְ שֶׁל הַטָּרַנְטוּלָה',
    icon: '🕸️',
    total: 3,
    ground: 'assets/tarantula-maze-ground.svg',
    bed: 'assets/tarantula-maze-bed.svg',
    home: 'assets/tarantula-maze-home.svg',
    firefly: 'assets/tarantula-maze-firefly.svg',
    spider: 'assets/tarantula-maze-#.svg',
    looks: ['down', 'down2', 'up', 'up2', 'side', 'side2'],
    say: 'עִזְרוּ לַטָּרַנְטוּלָה לְהַגִּיעַ הַבַּיְתָה. הוֹבִילוּ אוֹתָהּ בַּמְּחִלּוֹת.',
    audio: 'assets/audio/tarantula-maze.m4a',
    words: ['יֹפִי! עַכְשָׁו מָבוֹךְ קְצָת יוֹתֵר אָרֹךְ.', 'מְצֻיָּן! וְעַכְשָׁו, הַמָּבוֹךְ הָאַחֲרוֹן.'],
    wordsAudio: 'assets/audio/tarantula-next-#.m4a',
    done: 'כָּל הַכָּבוֹד! הַטָּרַנְטוּלָה בַּבַּיִת!',
    doneAudio: 'assets/audio/tarantula-done.m4a'
  },
  facts: [
    { id: 'tarantula-legs', image: 'assets/fact-tarantula-legs.svg', imageAlt: 'טרנטולה, ומספרים מאחת עד שמונה ליד הרגליים', audio: 'assets/audio/fact-tarantula-legs.m4a',
      text: 'לְכָל הָעַכָּבִישִׁים יֵשׁ שְׁמוֹנֶה רַגְלַיִם. הָרַגְלַיִם שֶׁל הַטָּרַנְטוּלָה גַּם שְׂעִירוֹת!' },
    { id: 'tarantula-burrow', image: 'assets/fact-tarantula-burrow.svg', imageAlt: 'חתך של מחילה באדמה, מרופדת בקורים לבנים, וטרנטולה בתוכה', audio: 'assets/audio/fact-tarantula-burrow.m4a',
      text: 'הַטָּרַנְטוּלָה גָּרָה בִּמְחִלָּה בָּאֲדָמָה. הִיא מְרַפֶּדֶת אוֹתָהּ בְּקוּרִים רַכִּים.' },
    { id: 'tarantula-hair', image: 'assets/fact-tarantula-hair.svg', imageAlt: 'תקריב של טרנטולה עם שמונה עיניים, ושערות שמרגישות רעד', audio: 'assets/audio/fact-tarantula-hair.m4a',
      text: 'לַטָּרַנְטוּלָה יֵשׁ שְׁמוֹנֶה עֵינַיִם, אֲבָל הִיא רוֹאָה חַלָּשׁ. הַשְּׂעָרוֹת שֶׁלָּהּ מַרְגִּישׁוֹת כָּל רַעַד.' },
    { id: 'tarantula-molt', image: 'assets/fact-tarantula-molt.svg', imageAlt: 'טרנטולה ליד הקליפה הריקה והישנה שלה', audio: 'assets/audio/fact-tarantula-molt.m4a',
      text: 'כְּשֶׁהַטָּרַנְטוּלָה גְּדֵלָה, הִיא מַחֲלִיפָה אֶת הַקְּלִפָּה שֶׁלָּהּ, כְּמוֹ בֶּגֶד קָטָן מִדַּי.' },
    { id: 'tarantula-old', image: 'assets/fact-tarantula-old.svg', imageAlt: 'טרנטולה קטנה ליד רגל של דינוזאור', audio: 'assets/audio/fact-tarantula-old.m4a',
      text: 'מִשְׁפַּחַת הַטָּרַנְטוּלוֹת חָיְתָה כְּבָר בִּימֵי הַדִּינוֹזָאוּרִים.' },
    { id: 'tarantula-giant', image: 'assets/fact-tarantula-giant.svg', imageAlt: 'טרנטולה ענקית על צלחת', audio: 'assets/audio/fact-tarantula-giant.m4a',
      text: 'בִּדְרוֹם אָמֶרִיקָה חַיָּה הַטָּרַנְטוּלָה הַגְּדוֹלָה בָּעוֹלָם. הִיא גְּדוֹלָה כְּמוֹ צַלַּחַת!' }
  ]
});
