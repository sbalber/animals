'use strict';
// Content only. `audio` fields take a path to a recorded narration file; while null, the browser's Hebrew voice is used.
window.ANIMALS = [
  {
    id: 'camel',
    name: 'גָּמָל',
    title: 'הַגָּמָל',
    habitat: 'desert',
    image: 'assets/camel.svg',
    imageAlt: 'איור של גמל במדבר',
    // Synthetic, so it is always shown with this note.
    call: { src: 'assets/audio/camel-call.m4a', label: 'השמעת קול הגמל', note: '🐪 קול להמחשה' },
    video: { title: 'הַמַּסָּע הַמֻּפְלָא שֶׁל הַגָּמָל', duration: 'שְׁתֵּי דַּקּוֹת', 
      // The browser plays the first source it can. They differ in container, picture and sound encoding on purpose.
      sources: [
        { src: 'assets/video/camel-film-2.webm', type: 'video/webm; codecs="vp8, vorbis"' },
        { src: 'assets/video/camel-film-2.mp4', type: 'video/mp4; codecs="vp09.00.31.08, mp4a.40.2"' }
      ],
      poster: 'assets/video/camel-film.jpg' },
    puzzle: { title: 'פָּאזֶל הַגָּמָל', image: 'assets/camel-puzzle.svg', width: 1200, height: 900, cols: 6, rows: 5 },
    facts: [
      { id: 'humps', image: 'assets/fact-humps.svg', imageAlt: 'גמל עם דבשת אחת וגמל עם שתי דבשות', audio: 'assets/audio/fact-humps.m4a',
        text: 'יֵשׁ גְּמַלִּים עִם דַּבֶּשֶׁת אַחַת וְיֵשׁ גְּמַלִּים עִם שְׁתֵּי דַּבָּשׁוֹת. גְּמַלִּים עִם דַּבֶּשֶׁת אַחַת חַיִּים בְּעִקָּר בְּאַפְרִיקָה וּבַמִּזְרָח הַתִּיכוֹן. גְּמַלִּים עִם שְׁתֵּי דַּבָּשׁוֹת חַיִּים בְּעִקָּר בְּמֶרְכַּז אַסְיָה.' },
      { id: 'hump', image: 'assets/fact-hump.svg', imageAlt: 'גמל שהשומן בדבשת שלו מסומן, וטיפת מים מחוקה', audio: 'assets/audio/fact-hump.m4a',
        text: 'בַּדַּבֶּשֶׁת שֶׁל הַגָּמָל אֵין מַיִם! הַגָּמָל אוֹגֵר בָּהּ שֻׁמָּן.' },
      { id: 'eyelashes', image: 'assets/fact-eyelashes.svg', imageAlt: 'עין של גמל עם ריסים ארוכים וגרגירי חול', audio: 'assets/audio/fact-eyelashes.m4a',
        text: 'לַגָּמָל יֵשׁ רִיסִים אֲרֻכִּים. הֵם מְגִנִּים עַל עֵינָיו מִפְּנֵי הַחוֹל.' },
      { id: 'feet', image: 'assets/fact-feet.svg', imageAlt: 'כף רגל רחבה של גמל על החול', audio: 'assets/audio/fact-feet.m4a',
        text: 'לַגָּמָל יֵשׁ כַּפּוֹת רַגְלַיִם רְחָבוֹת. הֵן עוֹזְרוֹת לוֹ לָלֶכֶת עַל הַחוֹל.' },
      { id: 'water', image: 'assets/fact-water.svg', imageAlt: 'גמל במדבר ליד בריכת מים קטנה', audio: 'assets/audio/fact-water.m4a',
        text: 'הַגָּמָל יָכוֹל לִחְיוֹת זְמַן רַב בְּלִי לִשְׁתּוֹת מַיִם. גּוּפוֹ מֻתְאָם לְחַיִּים בַּמִּדְבָּר.' },
      { id: 'llama', image: 'assets/fact-llama.svg', imageAlt: 'למה לבנה ואלפקה חומה שיורקת, על רקע הרים', audio: 'assets/audio/fact-llama.m4a',
        text: 'הַלָּמָה הִיא קְרוֹבַת מִשְׁפָּחָה שֶׁל הַגָּמָל! הִיא חַיָּה בִּדְרוֹם אָמֶרִיקָה, וְאֵין לָהּ דַּבֶּשֶׁת. וְהָאַלְפָּקָה יוֹרֶקֶת!' }
    ]
  },
  {
    id: 'whale',
    name: 'לִוְיָתָן',
    title: 'הַלִּוְיָתָן',
    habitat: 'sea',
    image: 'assets/whale.svg',
    imageAlt: 'איור של לוויתן כחול וגור בים',
    call: { src: 'assets/audio/whale-call.m4a', label: 'השמעת קול הלוויתן', note: '🐋 הקלטה אמיתית של לוויתן גדול־סנפיר' },
    video: { title: 'הַמַּסָּע הַמֻּפְלָא שֶׁל הַלִּוְיָתָן', duration: 'כִּשְׁתֵּי דַּקּוֹת', credit: 'הקריינות נוצרה במחשב. קול הלוויתן: NPS',
      sources: [
        { src: 'assets/video/whale-film.webm', type: 'video/webm; codecs="vp8, vorbis"' },
        { src: 'assets/video/whale-film.mp4', type: 'video/mp4; codecs="vp09.00.31.08, mp4a.40.2"' }
      ],
      poster: 'assets/video/whale-film.jpg' },
    // Join the dots instead of a jigsaw. Points run clockwise around the outline drawn in the picture.
    dots: { title: 'מָה מִסְתַּתֵּר כָּאן?', image: 'assets/whale-dots.svg', width: 1200, height: 900,
      say: 'חַבְּרוּ אֶת הַנְּקֻדּוֹת לְפִי הַסֵּדֶר: אַחַת, שְׁתַּיִם, שָׁלוֹשׁ, וְתִרְאוּ מָה מִסְתַּתֵּר!', audio: 'assets/audio/whale-dots.m4a',
      done: 'כָּל הַכָּבוֹד! גִּלִּיתֶם לִוְיָתָן!', doneAudio: 'assets/audio/whale-done.m4a',
      inside: [7, 16, 17],
      points: [[1080, 434], [1033, 548], [933, 624], [830, 657], [778, 738], [664, 785], [692, 671], [565, 638], [451, 581], [352, 501], [277, 396], [130, 311], [248, 273], [343, 150], [357, 335], [437, 396], [536, 363], [659, 321], [792, 292], [924, 297], [1028, 349]] },
    facts: [
      { id: 'biggest', image: 'assets/fact-whale-biggest.svg', imageAlt: 'לוויתן כחול ענק, ולידו דינוזאור וסירה קטנים ממנו', audio: 'assets/audio/fact-whale-biggest.m4a',
        text: 'הַלִּוְיָתָן הַכָּחֹל הוּא הַחַיָּה הַגְּדוֹלָה בְּיוֹתֵר שֶׁחָיְתָה אֵי פַּעַם. הוּא גָּדוֹל אֲפִלּוּ מֵהַדִּינוֹזָאוּרִים!' },
      { id: 'mammal', image: 'assets/fact-whale-mammal.svg', imageAlt: 'אימא לוויתנית וגור צמוד אליה', audio: 'assets/audio/fact-whale-mammal.m4a',
        text: 'הַלִּוְיָתָן הוּא לֹא דָּג, הוּא יוֹנֵק. הָאִמָּא מֵינִיקָה אֶת הַגּוּר שֶׁלָּהּ בְּחָלָב.' },
      { id: 'breath', image: 'assets/fact-whale-breath.svg', imageAlt: 'לוויתן עולה מהמים ופולט סילון אדים מראשו', audio: 'assets/audio/fact-whale-breath.m4a',
        text: 'בְּרֹאשׁ הַלִּוְיָתָן, לְמַעְלָה, יֵשׁ פֶּתַח נְשִׁימָה. כְּשֶׁהוּא עוֹלֶה מֵהַמַּיִם, הוּא נוֹשֵׁם דַּרְכּוֹ אֲוִיר.' },
      { id: 'baleen', image: 'assets/fact-whale-baleen.svg', imageAlt: 'לוויתן פותח פה עם מזיפות מול להקת סרטנים קטנים', audio: 'assets/audio/fact-whale-baleen.m4a',
        text: 'יֵשׁ לִוְיְתָנִים בְּלִי שִׁנַּיִם. יֵשׁ לָהֶם מְזִיפוֹת, שֶׁמְּסַנְּנוֹת מִן הַמַּיִם אֹכֶל קָטָן.' },
      { id: 'dolphin', image: 'assets/fact-whale-dolphin.svg', imageAlt: 'שני דולפינים קופצים ולוויתן מאחוריהם', audio: 'assets/audio/fact-whale-dolphin.m4a',
        text: 'הַדּוֹלְפִין הוּא קְרוֹב מִשְׁפָּחָה שֶׁל הַלִּוְיָתָן. גַּם הוּא יוֹנֵק, וְגַם הוּא נוֹשֵׁם אֲוִיר.' },
      { id: 'pakicetus', image: 'assets/fact-whale-pakicetus.svg', imageAlt: 'פקיצטוס, חיה חומה עם ארבע רגליים וזנב, ליד נחל', audio: 'assets/audio/fact-whale-pakicetus.m4a',
        text: 'פָּקִיצֶטוּס הָיָה בְּגֹדֶל שֶׁל עֵז, וְהָיוּ לוֹ אַרְבַּע רַגְלַיִם. הַמִּשְׁפָּחָה שֶׁלּוֹ נִכְנְסָה לַמַּיִם, וְאַחֲרֵי מִילְיוֹנֵי שָׁנִים הִתְפַּתְּחוּ מִמֶּנָּה לִוְיְתָנִים וְדוֹלְפִינִים.' }
    ]
  },
  {
    id: 'penguin',
    name: 'פִּינְגְּוִין',
    title: 'הַפִּינְגְּוִין',
    habitat: 'polar',
    image: 'assets/penguin.svg',
    imageAlt: 'איור של פינגווין קיסרי וגוזל על הקרח',
    call: { src: 'assets/audio/penguin-call.m4a', label: 'השמעת קול הפינגווין', note: '🐧 הקלטה אמיתית של פינגווינים בגן חיות' },
    video: { title: 'הַמַּסָּע הַמֻּפְלָא שֶׁל הַפִּינְגְּוִין', duration: 'כִּשְׁתֵּי דַּקּוֹת', credit: 'הקריינות נוצרה במחשב. קול הפינגווינים: Bidone, Freesound',
      sources: [
        { src: 'assets/video/penguin-film.webm', type: 'video/webm; codecs="vp8, vorbis"' },
        { src: 'assets/video/penguin-film.mp4', type: 'video/mp4; codecs="vp09.00.31.08, mp4a.40.2"' }
      ],
      poster: 'assets/video/penguin-film.jpg' },
    // The diving game: catch every fish, then swim home to the chick. `#` in wordsAudio is the number caught.
    dive: { title: 'פִּינְגְּוִין צוֹלֵל', image: 'assets/penguin-dive.svg', width: 1200, height: 900, count: 10,
      penguin: 'assets/penguin-swim.svg', fish: 'assets/penguin-fish.svg', chick: 'assets/penguin-chick.svg', adult: 'assets/penguin-stand.svg',
      say: 'עִזְרוּ לַפִּינְגְּוִין לִתְפֹּס עֲשָׂרָה דָּגִים. הָזִיזוּ אוֹתוֹ בָּאֶצְבַּע מִתַּחַת לַמַּיִם. הַגּוֹזָל מְחַכֶּה עַל הַקֶּרַח!', audio: 'assets/audio/penguin-dive.m4a',
      words: ['דָּג אֶחָד!', 'שְׁנֵי דָּגִים!', 'שְׁלוֹשָׁה דָּגִים!', 'אַרְבָּעָה דָּגִים!', 'חֲמִשָּׁה דָּגִים!', 'שִׁשָּׁה דָּגִים!', 'שִׁבְעָה דָּגִים!', 'שְׁמוֹנָה דָּגִים!', 'תִּשְׁעָה דָּגִים!', 'עֲשָׂרָה דָּגִים! עַכְשָׁו חִזְרוּ אֶל הַגּוֹזָל.'], wordsAudio: 'assets/audio/penguin-count-#.m4a',
      done: 'כָּל הַכָּבוֹד! הַגּוֹזָל שָׂבֵעַ וְשָׂמֵחַ!', doneAudio: 'assets/audio/penguin-done.m4a' },
    facts: [
      { id: 'bird', image: 'assets/fact-penguin-bird.svg', imageAlt: 'פינגווין שוחה מתחת לקרח ליד שני דגים', audio: 'assets/audio/fact-penguin-bird.m4a',
        text: 'הַפִּינְגְּוִין הוּא צִפּוֹר שֶׁלֹּא עָפָה בָּאֲוִיר. בַּמַּיִם הוּא שׂוֹחֶה בְּעֶזְרַת הַכְּנָפַיִם.' },
      { id: 'albatross', image: 'assets/fact-penguin-albatross.svg', imageAlt: 'אלבטרוס דואה מעל המים ופינגווין שוחה מתחתיו', audio: 'assets/audio/fact-penguin-albatross.m4a',
        text: 'הָאַלְבַּטְרוֹס הוּא בֶּן דּוֹד רָחוֹק שֶׁל הַפִּינְגְּוִין. הַכְּנָפַיִם שֶׁלּוֹ אֲרֻכּוֹת, וְהוּא דּוֹאֶה מֵעַל הַגַּלִּים.' },
      { id: 'ichthyornis', image: 'assets/fact-penguin-ichthyornis.svg', imageAlt: 'עוף ים קדמון עם שיניים קטנות במקור, ומאחוריו הר געש ודינוזאורים', audio: 'assets/audio/fact-penguin-ichthyornis.m4a',
        text: 'אִיכְתִּיאוֹרְנִיס הָיָה עוֹף יָם קַדְמוֹן, בִּימֵי הַדִּינוֹזָאוּרִים. הוּא הָיָה דּוֹמֶה לְשַׁחַף, וְהָיוּ לוֹ שִׁנַּיִם!' },
      { id: 'egg', image: 'assets/fact-penguin-egg.svg', imageAlt: 'אבא פינגווין קיסרי עם ביצה על כפות הרגליים', audio: 'assets/audio/fact-penguin-egg.m4a',
        text: 'אַבָּא פִּינְגְּוִין קֵיסָרִי שׁוֹמֵר עַל הַבֵּיצָה עַל כַּפּוֹת הָרַגְלַיִם שֶׁלּוֹ, כְּדֵי שֶׁלֹּא תִּתְקָרֵר.' },
      { id: 'huddle', image: 'assets/fact-penguin-huddle.svg', imageAlt: 'קבוצה גדולה של פינגווינים צמודים זה לזה בשלג', audio: 'assets/audio/fact-penguin-huddle.m4a',
        text: 'כְּשֶׁקַּר מְאוֹד, הַפִּינְגְּוִינִים הַקֵּיסָרִיִּים מִצְטוֹפְפִים יַחַד. כָּךְ הֵם מִתְחַמְּמִים.' },
      { id: 'giant', image: 'assets/fact-penguin-giant.svg', imageAlt: 'פינגווין ענק מן העבר, ולידו פינגווין קיסרי קטן ממנו', audio: 'assets/audio/fact-penguin-giant.m4a',
        text: 'לִפְנֵי מִילְיוֹנֵי שָׁנִים הָיוּ פִּינְגְּוִינִים עֲנָקִיִּים, גְּדוֹלִים יוֹתֵר מִן הַפִּינְגְּוִין הַקֵּיסָרִי!' }
    ]
  }
];
window.HABITATS = [
  { id: 'desert', name: 'מִדְבָּר', icon: '🏜️' },
  { id: 'forest', name: 'יַעַר', icon: '🌳' },
  { id: 'sea', name: 'יָם', icon: '🌊' },
  { id: 'savanna', name: 'סָוָאנָה', icon: '🌾' },
  { id: 'polar', name: 'אֵזוֹרֵי הַקֹּטֶב', icon: '❄️' },
  { id: 'mountains', name: 'הָרִים', icon: '⛰️' }
];
// Places, shaped like the animals but with a `continent` instead of a `habitat`. A continent without places is shown as coming later.
window.PLACES = [];
window.CONTINENTS = [
  { id: 'africa', name: 'אַפְרִיקָה', icon: '🌍' },
  { id: 'asia', name: 'אַסְיָה', icon: '🏯' },
  { id: 'europe', name: 'אֵירוֹפָּה', icon: '🏰' },
  { id: 'north-america', name: 'צְפוֹן אָמֶרִיקָה', icon: '🗽' },
  { id: 'south-america', name: 'דְּרוֹם אָמֶרִיקָה', icon: '⛰️' },
  { id: 'australia', name: 'אוֹסְטְרַלְיָה', icon: '🦘' }
];
