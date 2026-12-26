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
        { src: 'assets/video/camel-film-3.webm', type: 'video/webm; codecs="vp8, vorbis"' },
        { src: 'assets/video/camel-film-3.mp4', type: 'video/mp4; codecs="vp09.00.31.08, mp4a.40.2"' }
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
        { src: 'assets/video/whale-film-3.webm', type: 'video/webm; codecs="vp8, vorbis"' },
        { src: 'assets/video/whale-film-3.mp4', type: 'video/mp4; codecs="vp09.00.31.08, mp4a.40.2"' }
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
        { src: 'assets/video/penguin-film-3.webm', type: 'video/webm; codecs="vp8, vorbis"' },
        { src: 'assets/video/penguin-film-3.mp4', type: 'video/mp4; codecs="vp09.00.31.08, mp4a.40.2"' }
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
  },
  {
    id: 'bear',
    name: 'דֹּב',
    title: 'הַדֹּב',
    habitat: 'forest',
    image: 'assets/bear.svg',
    imageAlt: 'איור של דובה חומה ושני גורים ביער',
    call: { src: 'assets/audio/bear-call.m4a', label: 'השמעת קול הדובים', note: '🐻 הקלטה אמיתית של אימא דובה וגורים' },
    video: { title: 'שָׁנָה שְׁלֵמָה עִם הַדֹּב', duration: 'כִּשְׁתֵּי דַּקּוֹת וָחֵצִי', credit: 'הקריינות נוצרה במחשב. קול הדובים: שירות הפארקים הלאומיים של ארצות הברית (NPS)',
      sources: [
        { src: 'assets/video/bear-film-3.webm', type: 'video/webm; codecs="vp8, vorbis"' },
        { src: 'assets/video/bear-film-3.mp4', type: 'video/mp4; codecs="vp09.00.31.08, mp4a.40.2"' }
      ],
      poster: 'assets/video/bear-film.jpg' },
    // Sums with animal cards. A task is [first, second, total, which of the three is missing]; `#` in a file name is the task number.
    sums: { title: 'חֶשְׁבּוֹן עִם חַיּוֹת',
      cards: [
        { id: 'panda', name: 'פַּנְדָּה', n: 2, image: 'assets/card-panda.svg' },
        { id: 'camel', name: 'גָּמָל', n: 3, image: 'assets/card-camel.svg' },
        { id: 'bear', name: 'דֹּב', n: 4, image: 'assets/card-bear.svg' },
        { id: 'penguin', name: 'פִּינְגְּוִין', n: 7, image: 'assets/card-penguin.svg' },
        { id: 'whale', name: 'לִוְיָתָן', n: 9, image: 'assets/card-whale.svg' }
      ],
      tasks: [['bear', 'camel', 'penguin', 2], ['bear', 'camel', 'penguin', 1], ['panda', 'panda', 'bear', 2], ['penguin', 'panda', 'whale', 2], ['penguin', 'panda', 'whale', 1]],
      say: 'בּוֹאוּ נַעֲשֶׂה חֶשְׁבּוֹן עִם הַחַיּוֹת! לְכָל חַיָּה יֵשׁ מִסְפָּר. אֵיזֶה קְלָף מַתְאִים בִּמְקוֹם סִימַן הַשְּׁאֵלָה?', audio: 'assets/audio/bear-sums.m4a',
      asks: ['דֹּב וְעוֹד גָּמָל, זֶה כַּמָּה?', 'דֹּב וְעוֹד מִי, זֶה פִּינְגְּוִין?', 'פַּנְדָּה וְעוֹד פַּנְדָּה, זֶה כַּמָּה?', 'פִּינְגְּוִין וְעוֹד פַּנְדָּה, זֶה כַּמָּה?', 'פִּינְגְּוִין וְעוֹד מִי, זֶה לִוְיָתָן?'], asksAudio: 'assets/audio/bear-ask-#.m4a',
      rights: ['נָכוֹן! אַרְבַּע וְעוֹד שָׁלוֹשׁ, זֶה שֶׁבַע.', 'נָכוֹן! אַרְבַּע וְעוֹד שָׁלוֹשׁ, זֶה שֶׁבַע.', 'נָכוֹן! שְׁתַּיִם וְעוֹד שְׁתַּיִם, זֶה אַרְבַּע.', 'נָכוֹן! שֶׁבַע וְעוֹד שְׁתַּיִם, זֶה תֵּשַׁע.'], rightsAudio: 'assets/audio/bear-right-#.m4a',
      miss: 'כִּמְעַט! נַסּוּ שׁוּב. אֶפְשָׁר לִסְפֹּר אֶת הַנְּקֻדּוֹת.', missAudio: 'assets/audio/bear-miss.m4a',
      done: 'נָכוֹן! שֶׁבַע וְעוֹד שְׁתַּיִם, זֶה תֵּשַׁע. כָּל הַכָּבוֹד! אֲסַפְתֶּם חֲמִשָּׁה כּוֹכָבִים!', doneAudio: 'assets/audio/bear-done.m4a' },
    facts: [
      { id: 'bear-winter', image: 'assets/fact-bear-winter.svg', imageAlt: 'דוב חום ישן במאורה מתחת לשלג', audio: 'assets/audio/fact-bear-winter.m4a',
        text: 'בִּימֵי הַחֹרֶף הַדֹּב יָשֵׁן בַּמְּאוּרָה. בְּמֶשֶׁךְ חֳדָשִׁים הוּא לֹא אוֹכֵל וְלֹא שׁוֹתֶה!' },
      { id: 'bear-cubs', image: 'assets/fact-bear-cubs.svg', imageAlt: 'דובה ישנה במאורה ושני גורים קטנטנים צמודים אליה', audio: 'assets/audio/fact-bear-cubs.m4a',
        text: 'גּוּרֵי הַדֻּבִּים נוֹלָדִים בַּמְּאוּרָה, בְּאֶמְצַע הַחֹרֶף. הֵם קְטַנְטַנִּים, וְהָעֵינַיִם שֶׁלָּהֶם עֲצוּמוֹת.' },
      { id: 'bear-salmon', image: 'assets/fact-bear-salmon.svg', imageAlt: 'דוב עומד בראש מפל ודג סלמון קופץ אליו', audio: 'assets/audio/fact-bear-salmon.m4a',
        text: 'יֵשׁ דֻּבִּים שֶׁעוֹמְדִים בַּמַּפָּל וּמְחַכִּים לַדָּגִים. כְּשֶׁסַּלְמוֹן קוֹפֵץ, הֵם תּוֹפְסִים אוֹתוֹ בַּפֶּה!' },
      { id: 'bear-polar', image: 'assets/fact-bear-polar.svg', imageAlt: 'למעלה דוב לבן על הקרח, ולמטה פינגווינים על הקרח', audio: 'assets/audio/fact-bear-polar.m4a',
        text: 'הַדֹּב הַלָּבָן חַי לְיַד הַקֹּטֶב הַצְּפוֹנִי, וְהַפִּינְגְּוִינִים חַיִּים בַּדָּרוֹם. בַּטֶּבַע הֵם אַף פַּעַם לֹא נִפְגָּשִׁים!' },
      { id: 'bear-panda', image: 'assets/fact-bear-panda.svg', imageAlt: 'פנדה ענקית יושבת ואוכלת במבוק', audio: 'assets/audio/fact-bear-panda.m4a',
        text: 'הַפַּנְדָּה הָעֲנָקִית הִיא דֹּב אֲמִתִּי. הִיא אוֹכֶלֶת כִּמְעַט רַק בַּמְבּוּק.' },
      { id: 'bear-redpanda', image: 'assets/fact-bear-redpanda.svg', imageAlt: 'פנדה אדומה עם זנב ארוך ומפוספס', audio: 'assets/audio/fact-bear-redpanda.m4a',
        text: 'הַפַּנְדָּה הָאֲדֻמָּה הִיא לֹא דֻּבָּה. הִיא קְרוֹבָה יוֹתֵר לַדְּבִיבוֹן!' }
    ]
  },
  {
    id: 'hippo',
    name: 'הִיפּוֹפּוֹטָם',
    title: 'הַהִיפּוֹפּוֹטָם',
    habitat: 'savanna',
    image: 'assets/hippo.svg',
    imageAlt: 'איור של היפופוטם וגור במים',
    call: { src: 'assets/audio/hippo-call.m4a', label: 'קול ההיפופוטם, להמחשה', note: 'קוֹל לְהַמְחָשָׁה' },
    video: { title: 'הַהִיפּוֹפּוֹטָם וּבֶן הַדּוֹד מֵהַבֹּץ', duration: 'כִּשְׁתֵּי דַּקּוֹת', credit: 'הקריינות נוצרה במחשב. קול ההיפופוטם: להמחשה',
      sources: [
        { src: 'assets/video/hippo-film-3.webm', type: 'video/webm; codecs="vp8, vorbis"' },
        { src: 'assets/video/hippo-film-3.mp4', type: 'video/mp4; codecs="vp09.00.31.08, mp4a.40.2"' }
      ],
      poster: 'assets/video/hippo-film.jpg' },
    // The tooth-cleaning game: eight teeth. words are said after each of the first seven, done after the last.
    brush: { title: 'דָּגִים מְנַקִּים שִׁנַּיִם', image: 'assets/hippo-mouth.svg', tooth: 'assets/hippo-tooth.svg', dirt: 'assets/hippo-dirt.svg', fish: 'assets/hippo-fish.svg', smile: 'assets/hippo-smile.svg',
      say: 'עִזְרוּ לַדָּג לְנַקּוֹת אֶת הַשִּׁנַּיִם! הָזִיזוּ אוֹתוֹ הָלוֹךְ וָשׁוֹב עַל כָּל שֵׁן, עַד שֶׁהִיא מַבְרִיקָה.', audio: 'assets/audio/hippo-brush.m4a',
      words: ['שֵׁן אַחַת נְקִיָּה!', 'שְׁתֵּי שִׁנַּיִם נְקִיּוֹת!', 'שָׁלוֹשׁ שִׁנַּיִם נְקִיּוֹת!', 'אַרְבַּע שִׁנַּיִם נְקִיּוֹת!', 'חָמֵשׁ שִׁנַּיִם נְקִיּוֹת!', 'שֵׁשׁ שִׁנַּיִם נְקִיּוֹת!', 'שֶׁבַע שִׁנַּיִם נְקִיּוֹת!'], wordsAudio: 'assets/audio/hippo-count-#.m4a',
      done: 'שְׁמוֹנֶה שִׁנַּיִם נְקִיּוֹת! כָּל הַכָּבוֹד! הַהִיפּוֹפּוֹטָם מְחַיֵּךְ!', doneAudio: 'assets/audio/hippo-done.m4a' },
    facts: [
      { id: 'hippo-elomeryx', image: 'assets/fact-hippo-elomeryx.svg', imageAlt: 'אלומריקס, חיה חומה עם ראש ארוך, ליד ביצה', audio: 'assets/audio/fact-hippo-elomeryx.m4a',
        text: 'אֱלוֹמֶרִיקְס חַי לִפְנֵי יוֹתֵר מִשְּׁלוֹשִׁים מִילְיוֹן שָׁנָה. מֵהַמִּשְׁפָּחָה שֶׁלּוֹ בָּאוּ הַהִיפּוֹפּוֹטָמִים.' },
      { id: 'hippo-whale', image: 'assets/fact-hippo-whale.svg', imageAlt: 'היפופוטם, לווייתן ודולפין יחד', audio: 'assets/audio/fact-hippo-whale.m4a',
        text: 'הַקְּרוֹבִים בְּיוֹתֵר לַהִיפּוֹפּוֹטָם הֵם הַלִּוְיְתָנִים וְהַדּוֹלְפִינִים. לֹא הַסּוּס, וְלֹא הַפִּיל!' },
      { id: 'hippo-walk', image: 'assets/fact-hippo-walk.svg', imageAlt: 'היפופוטם הולך על קרקעית הנהר', audio: 'assets/audio/fact-hippo-walk.m4a',
        text: 'הַהִיפּוֹפּוֹטָם כִּמְעַט לֹא שׂוֹחֶה. הוּא הוֹלֵךְ וּמְקַפֵּץ עַל קַרְקָעִית הַנָּהָר.' },
      { id: 'hippo-mouth', image: 'assets/fact-hippo-mouth.svg', imageAlt: 'היפופוטם פותח פה ענקי, ובתוכו יושב אדם, להמחשת הגודל', audio: 'assets/audio/fact-hippo-mouth.m4a',
        text: 'הַפֶּה שֶׁל הַהִיפּוֹפּוֹטָם נִפְתָּח לְגֹבַהּ שֶׁל יוֹתֵר מִמֶּטֶר. אֲפִלּוּ אָדָם מְבֻגָּר, בִּישִׁיבָה, הָיָה נִכְנָס שָׁם!' },
      { id: 'hippo-fish', image: 'assets/fact-hippo-fish.svg', imageAlt: 'דגים קטנים שוחים ליד הפה הפתוח של ההיפופוטם', audio: 'assets/audio/fact-hippo-fish.m4a',
        text: 'יֵשׁ דָּגִים שֶׁשּׂוֹחִים לְתוֹךְ הַפֶּה שֶׁל הַהִיפּוֹפּוֹטָם, וּמְנַקִּים לוֹ אֶת הַשִּׁנַּיִם!' },
      { id: 'hippo-sunscreen', image: 'assets/fact-hippo-sunscreen.svg', imageAlt: 'היפופוטם בשמש, ועל העור שלו טיפות אדומות', audio: 'assets/audio/fact-hippo-sunscreen.m4a',
        text: 'לָעוֹר שֶׁל הַהִיפּוֹפּוֹטָם יֵשׁ קְרֵם הֲגָנָה מִשֶּׁלּוֹ: נוֹזֵל אָדֹם, שֶׁשּׁוֹמֵר עָלָיו מֵהַשֶּׁמֶשׁ.' }
    ]
  },
  {
    id: 'kangaroo',
    name: 'קֶנְגּוּרוּ',
    title: 'הַקֶּנְגּוּרוּ',
    habitat: 'desert',
    image: 'assets/kangaroo.svg',
    imageAlt: 'איור של אימא קנגורו עם גור בכיס, ולידה גור שקופץ',
    call: { src: 'assets/audio/kangaroo-hello.m4a', label: 'מי זה? הקראה', note: 'זֶה הַקֶּנְגּוּרוּ, אַלּוּף הַקְּפִיצוֹת! בּוֹאוּ נִקְפֹּץ אִתּוֹ לְאוֹסְטְרַלְיָה!' },
    video: { title: 'קְפִיצָה גְּדוֹלָה: הַקֶּנְגּוּרוּ', duration: 'כִּשְׁתֵּי דַּקּוֹת', credit: 'הקריינות נוצרה במחשב',
      sources: [
        { src: 'assets/video/kangaroo-film-3.webm', type: 'video/webm; codecs="vp8, vorbis"' },
        { src: 'assets/video/kangaroo-film-3.mp4', type: 'video/mp4; codecs="vp09.00.31.08, mp4a.40.2"' }
      ],
      poster: 'assets/video/kangaroo-film.jpg' },
    // The hopping game. `#` in shape and asksAudio is the shape's name.
    hop: { title: 'קוֹפְצִים עַל הַצּוּרוֹת', turns: 8, shapes: ['circle', 'triangle', 'square', 'star', 'heart', 'moon'],
      names: { circle: 'עיגול', triangle: 'משולש', square: 'ריבוע', star: 'כוכב', heart: 'לב', moon: 'ירח' },
      shape: 'assets/kangaroo-shape-#.svg', stone: 'assets/kangaroo-stone.svg', ground: 'assets/kangaroo-ground.svg', sit: 'assets/kangaroo-sit.svg', air: 'assets/kangaroo-air.svg', home: 'assets/kangaroo-home.svg', joey: 'assets/kangaroo-joey.svg',
      say: 'בּוֹאוּ נִקְפֹּץ עִם הַקֶּנְגּוּרוּ! הַקְשִׁיבוּ, וְקִפְצוּ עַל הַצּוּרָה הַנְּכוֹנָה. בַּסּוֹף מְחַכֶּה הַגּוּר!', audio: 'assets/audio/kangaroo-hop.m4a',
      asks: { circle: 'עַכְשָׁו קִפְצוּ עַל הָעִגּוּל!', triangle: 'עַכְשָׁו קִפְצוּ עַל הַמְּשֻׁלָּשׁ!', square: 'עַכְשָׁו קִפְצוּ עַל הָרִבּוּעַ!', star: 'עַכְשָׁו קִפְצוּ עַל הַכּוֹכָב!', heart: 'עַכְשָׁו קִפְצוּ עַל הַלֵּב!', moon: 'עַכְשָׁו קִפְצוּ עַל הַיָּרֵחַ!' }, asksAudio: 'assets/audio/kangaroo-hop-#.m4a',
      miss: 'כִּמְעַט! נַסּוּ אֶבֶן אַחֶרֶת.', missAudio: 'assets/audio/kangaroo-miss.m4a',
      done: 'כָּל הַכָּבוֹד! הִגַּעְתֶּם אֶל הַגּוּר, וְהַגּוּר קָפַץ לַכִּיס!', doneAudio: 'assets/audio/kangaroo-done.m4a' },
    facts: [
      { id: 'kangaroo-journey', image: 'assets/fact-kangaroo-journey.svg', imageAlt: 'מפה להמחשה: דרום אמריקה, אנטארקטיקה ואוסטרליה מחוברות, וחיה קטנה הולכת ביניהן', audio: 'assets/audio/fact-kangaroo-journey.m4a',
        text: 'הָאָבוֹת הַקְּדוּמִים שֶׁל הַקֶּנְגּוּרוּ הִגִּיעוּ מִדְּרוֹם אָמֶרִיקָה. הֵם עָבְרוּ דֶּרֶךְ אַנְטַאַרְקְטִיקָה, כְּשֶׁהַיַּבָּשׁוֹת הָיוּ מְחֻבָּרוֹת.' },
      { id: 'kangaroo-jump', image: 'assets/fact-kangaroo-jump.svg', imageAlt: 'קנגורו קופץ מעל שתי מכוניות, ומתחתיהן סרגל של שמונה מטרים', audio: 'assets/audio/fact-kangaroo-jump.m4a',
        text: 'בִּקְפִיצָה אַחַת הַקֶּנְגּוּרוּ הָאָדֹם עוֹבֵר שְׁמוֹנָה מֶטְרִים. זֶה כְּמוֹ שְׁתֵּי מְכוֹנִיּוֹת!' },
      { id: 'kangaroo-bean', image: 'assets/fact-kangaroo-bean.svg', imageAlt: 'כף יד, ועליה גור קנגורו זעיר ולידו שעועית', audio: 'assets/audio/fact-kangaroo-bean.m4a',
        text: 'גּוּר קֶנְגּוּרוּ נוֹלָד קָטָן, קָטָן כְּמוֹ שְׁעוּעִית. הוּא מְטַפֵּס לְבַד עַד לַכִּיס שֶׁל אִמָּא.' },
      { id: 'kangaroo-pouch', image: 'assets/fact-kangaroo-pouch.svg', imageAlt: 'גור קנגורו מציץ מתוך הכיס', audio: 'assets/audio/fact-kangaroo-pouch.m4a',
        text: 'הַגּוּר גָּר בַּכִּיס בְּעֵרֶךְ שְׁמוֹנָה חֳדָשִׁים. שָׁם הוּא שׁוֹתֶה חָלָב וְגָדֵל.' },
      { id: 'kangaroo-giant', image: 'assets/fact-kangaroo-giant.svg', imageAlt: 'פרוקופטודון, קנגורו ענק וקדום, גבוה יותר מהאדם שלידו', audio: 'assets/audio/fact-kangaroo-giant.m4a',
        text: 'הַפְּרוֹקוֹפְּטוֹדוֹן הָיָה קֶנְגּוּרוּ עֲנָק. הוּא הָיָה גָּבוֹהַּ יוֹתֵר מֵאַבָּא וְאִמָּא, וּבְכָל רֶגֶל הָיְתָה לוֹ אֶצְבַּע אַחַת גְּדוֹלָה.' },
      { id: 'kangaroo-family', image: 'assets/fact-kangaroo-family.svg', imageAlt: 'קנגורו עם גור בכיס, קואלה ווומבט', audio: 'assets/audio/fact-kangaroo-family.m4a',
        text: 'גַּם לַקּוֹאָלָה וְגַם לַוּוֹמְבָּט יֵשׁ כִּיס. לְכֻלָּם קוֹרְאִים חַיּוֹת כִּיס.' }
    ]
  }
];
window.HABITATS = [
  { id: 'desert', name: 'מִדְבָּר', icon: '🏜️' },
  { id: 'forest', name: 'יַעַר', icon: '🌳' },
  { id: 'field', name: 'שָׂדֶה', icon: '🌼' },
  { id: 'sea', name: 'יָם', icon: '🌊' },
  { id: 'savanna', name: 'סָוָאנָה', icon: '🌾' },
  { id: 'polar', name: 'אֵזוֹרֵי הַקֹּטֶב', icon: '❄️' },
  { id: 'mountains', name: 'הָרִים', icon: '⛰️' }
];
// Places, shaped like the animals but with a `continent` instead of a `habitat`. A continent without places is shown as coming later.
window.PLACES = [
  {
    id: 'pyramids',
    name: 'פִּירָמִידוֹת',
    title: 'הַפִּירָמִידוֹת',
    continent: 'africa',
    image: 'assets/pyramids.svg',
    imageAlt: 'איור של פירמידות במדבר, הספינקס וגמל',
    call: { src: 'assets/audio/pyramids-hello.m4a', label: 'מה זה? הקראה', note: 'הַפִּירָמִידוֹת שֶׁל מִצְרַיִם. בּוֹאוּ נְגַלֶּה מִי בָּנָה אוֹתָן, וְאֵיךְ!' },
    video: { title: 'הַסּוֹד שֶׁל הַפִּירָמִידוֹת', duration: 'כִּשְׁתֵּי דַּקּוֹת', credit: 'הקריינות נוצרה במחשב',
      sources: [
        { src: 'assets/video/pyramids-film-3.webm', type: 'video/webm; codecs="vp8, vorbis"' },
        { src: 'assets/video/pyramids-film-3.mp4', type: 'video/mp4; codecs="vp09.00.31.08, mp4a.40.2"' }
      ],
      poster: 'assets/video/pyramids-film.jpg' },
    // The building game: ten stones, rows of 4, 3, 2 and 1. `#` in stone is the sign drawn on it.
    build: { title: 'בּוֹנִים פִּירָמִידָה', stone: 'assets/pyramids-stone-#.svg', signs: ['bird', 'water', 'eye', 'sun', 'snake', 'reed', 'house', 'sun', 'water', 'bird'],
      ground: 'assets/pyramids-ground.svg', sun: 'assets/pyramids-sun.svg', cap: 'assets/pyramids-cap.svg', sphinx: 'assets/pyramids-sphinx.svg', wink: 'assets/pyramids-sphinx-wink.svg',
      say: 'בּוֹאוּ נִבְנֶה פִּירָמִידָה! גִּרְרוּ כָּל אֶבֶן לַמָּקוֹם שֶׁלָּהּ. מַתְחִילִים מִלְּמַטָּה, וְעוֹלִים לְמַעְלָה.', audio: 'assets/audio/pyramids-build.m4a',
      hint: 'קֹדֶם שָׂמִים אֲבָנִים מִתַּחַת!', hintAudio: 'assets/audio/pyramids-hint.m4a',
      done: 'כָּל הַכָּבוֹד! בְּנִיתֶם פִּירָמִידָה!', doneAudio: 'assets/audio/pyramids-done.m4a' },
    facts: [
      { id: 'pyramids-tomb', image: 'assets/fact-pyramids-tomb.svg', imageAlt: 'פירמידה, ובתוכה חדר עם ארון זהב של מלך', audio: 'assets/audio/fact-pyramids-tomb.m4a',
        text: 'הַפִּירָמִידוֹת שֶׁל מִצְרַיִם נִבְנוּ לִפְנֵי יוֹתֵר מֵאַרְבַּעַת אֲלָפִים שָׁנָה. הֵן הָיוּ קְבָרִים שֶׁל מְלָכִים.' },
      { id: 'pyramids-tallest', image: 'assets/fact-pyramids-tallest.svg', imageAlt: 'פירמידה ענקית עם כתר, ולידה בתים קטנים', audio: 'assets/audio/fact-pyramids-tallest.m4a',
        text: 'הַפִּירָמִידָה הַגְּדוֹלָה הָיְתָה הַבִּנְיָן הַגָּבוֹהַּ בָּעוֹלָם בְּמֶשֶׁךְ יוֹתֵר מִשְּׁלוֹשֶׁת אֲלָפִים שָׁנָה!' },
      { id: 'pyramids-hieroglyphs', image: 'assets/fact-pyramids-hieroglyphs.svg', imageAlt: 'מצרי קדום מצייר על קיר ציפור, עין, נחש, מים ושמש', audio: 'assets/audio/fact-pyramids-hieroglyphs.m4a',
        text: 'הַמִּצְרִים הַקְּדוּמִים כָּתְבוּ בְּצִיּוּרִים. לַכְּתָב הַזֶּה קוֹרְאִים הִירוֹגְלִיפִים.' },
      { id: 'pyramids-sphinx', image: 'assets/fact-pyramids-sphinx.svg', imageAlt: 'הספינקס: פסל עם גוף של אריה וראש של אדם', audio: 'assets/audio/fact-pyramids-sphinx.m4a',
        text: 'לַסְּפִינְקְס יֵשׁ גּוּף שֶׁל אַרְיֵה וְרֹאשׁ שֶׁל אָדָם. פִּסְּלוּ אוֹתוֹ מִתּוֹךְ סֶלַע אֶחָד עֲנָקִי.' },
      { id: 'pyramids-workers', image: 'assets/fact-pyramids-workers.svg', imageAlt: 'שני פועלים מצרים מחזיקים לחם ליד תנור', audio: 'assets/audio/fact-pyramids-workers.m4a',
        text: 'הַפּוֹעֲלִים שֶׁבָּנוּ אֶת הַפִּירָמִידוֹת גָּרוּ בְּעִיר קְרוֹבָה. הָיְתָה שָׁם אֲפִלּוּ מַאֲפִיָּה שֶׁל לֶחֶם!' },
      { id: 'pyramids-maya', image: 'assets/fact-pyramids-maya.svg', imageAlt: 'פירמידת מדרגות עם מקדש בראשה, בתוך ג\'ונגל', audio: 'assets/audio/fact-pyramids-maya.m4a',
        text: 'גַּם בְּנֵי הַמָּאיָה, בְּאָמֶרִיקָה, בָּנוּ פִּירָמִידוֹת. לַפִּירָמִידוֹת שֶׁלָּהֶם הָיוּ מַדְרֵגוֹת, וְעַל רַבּוֹת מֵהֶן עָמַד מִקְדָּשׁ.' }
    ]
  },
  {
    id: 'continents',
    name: 'יַבָּשׁוֹת',
    title: 'כְּשֶׁכָּל הַיַּבָּשׁוֹת הָיוּ בְּיַחַד',
    continent: 'world',
    image: 'assets/continents.svg',
    imageAlt: 'איור להמחשה: כדור הארץ מחייך, וכל היבשות בו מחוברות',
    call: { src: 'assets/audio/continents-hello.m4a', label: 'מה זה? הקראה', note: 'הַיַּבָּשׁוֹת שֶׁל הָעוֹלָם. פַּעַם הֵן הָיוּ כֻּלָּן בְּיַחַד. בּוֹאוּ נְגַלֶּה אֵיךְ זֶה קָרָה!' },
    video: { title: 'כְּשֶׁכָּל הַיַּבָּשׁוֹת הָיוּ בְּיַחַד', duration: 'כִּשְׁתֵּי דַּקּוֹת', credit: 'הקריינות נוצרה במחשב. מפות העבר הן להמחשה',
      sources: [
        { src: 'assets/video/continents-film-3.webm', type: 'video/webm; codecs="vp8, vorbis"' },
        { src: 'assets/video/continents-film-3.mp4', type: 'video/mp4; codecs="vp09.00.31.08, mp4a.40.2"' }
      ],
      poster: 'assets/video/continents-film.jpg' },
    // The joining game: the seven pieces are drawn by js/drift.js; the keys are its names for them.
    drift: { title: 'מְחַבְּרִים אֶת הַיַּבָּשׁוֹת', globe: 'assets/continents-globe.svg', pause: 3700,
      say: 'בּוֹאוּ נְחַבֵּר אֶת הַיַּבָּשׁוֹת! גִּרְרוּ כָּל יַבֶּשֶׁת לַצְּלָלִית שֶׁלָּהּ.', audio: 'assets/audio/continents-join.m4a',
      pieces: {
        north: { label: 'צפון אמריקה', text: 'זֹאת צְפוֹן אָמֶרִיקָה!', audio: 'assets/audio/continents-name-north.m4a' },
        south: { label: 'דרום אמריקה', text: 'זֹאת דְּרוֹם אָמֶרִיקָה!', audio: 'assets/audio/continents-name-south.m4a' },
        africa: { label: 'אפריקה', text: 'זֹאת יַבֶּשֶׁת אַפְרִיקָה!', audio: 'assets/audio/continents-name-africa.m4a' },
        eurasia: { label: 'אירופה ואסיה', text: 'אֵלּוּ אֵירוֹפָּה וְאַסְיָה, בְּיַחַד!', audio: 'assets/audio/continents-name-eurasia.m4a' },
        india: { label: 'הודו', text: 'וְזֹאת הוֹדוּ, הִיא זָזָה מַהֵר מַהֵר!', audio: 'assets/audio/continents-name-india.m4a' },
        antarctica: { label: 'אנטארקטיקה', text: 'זֹאת יַבֶּשֶׁת אַנְטַארְקְטִיקָה!', audio: 'assets/audio/continents-name-antarctica.m4a' },
        australia: { label: 'אוסטרליה', text: 'זֹאת יַבֶּשֶׁת אוֹסְטְרַלְיָה!', audio: 'assets/audio/continents-name-australia.m4a' }
      },
      hint: 'הִיא לֹא מַתְאִימָה כָּאן. נַסּוּ מָקוֹם אַחֵר!', hintAudio: 'assets/audio/continents-hint.m4a',
      done: 'כָּל הַכָּבוֹד! חִבַּרְתֶּם אֶת פַּנְגֵּאָה! וְעַכְשָׁו, הַיַּבָּשׁוֹת מַפְלִיגוֹת לַמָּקוֹם שֶׁלָּהֶן הַיּוֹם.', doneAudio: 'assets/audio/continents-done.m4a' },
    facts: [
      { id: 'continents-pangaea', image: 'assets/fact-continents-pangaea.svg', imageAlt: 'מפה להמחשה: כל היבשות מחוברות ליבשת אחת, וים אחד סביבה', audio: 'assets/audio/fact-continents-pangaea.m4a',
        text: 'לִפְנֵי יוֹתֵר מִמָּאתַיִם מִילְיוֹן שָׁנָה, כָּל הַיַּבָּשׁוֹת הָיוּ יַבֶּשֶׁת אַחַת עֲנָקִית. קוֹרְאִים לָהּ הַיַּבֶּשֶׁת פַּנְגֵּאָה.' },
      { id: 'continents-coasts', image: 'assets/fact-continents-coasts.svg', imageAlt: 'מפה להמחשה: דרום אמריקה ואפריקה מתקרבות זו לזו, והחופים שלהן מתאימים', audio: 'assets/audio/fact-continents-coasts.m4a',
        text: 'הַחוֹפִים שֶׁל אַפְרִיקָה וְשֶׁל דְּרוֹם אָמֶרִיקָה מַתְאִימִים זֶה לָזֶה, כְּמוֹ חֲלָקִים שֶׁל פָּאזֶל.' },
      { id: 'continents-mesosaurus', image: 'assets/fact-continents-mesosaurus.svg', imageAlt: 'מזוזאורוס שוחה במים, ומתחתיו מאובן של מזוזאורוס בתוך אבן', audio: 'assets/audio/fact-continents-mesosaurus.m4a',
        text: 'הַמֶּזוֹזָאוּרוּס הָיָה זוֹחֵל שֶׁחַי בַּמַּיִם. אֶת הַמְּאֻבָּנִים שֶׁלּוֹ מָצְאוּ רַק בְּאַפְרִיקָה וּבִדְרוֹם אָמֶרִיקָה.' },
      { id: 'continents-himalaya', image: 'assets/fact-continents-himalaya.svg', imageAlt: 'הרים גבוהים עם שלג, ומתחתם חצים שדוחפים את האדמה משני הצדדים', audio: 'assets/audio/fact-continents-himalaya.m4a',
        text: 'הָרֵי הַהִימָלָאיָה נוֹלְדוּ כְּשֶׁהוֹדוּ הִתְנַגְּשָׁה בְּאַסְיָה. הֵם עֲדַיִן גְּדֵלִים, קְצָת בְּכָל שָׁנָה!' },
      { id: 'continents-nails', image: 'assets/fact-continents-nails.svg', imageAlt: 'אצבע עם ציפורן שגדלה, ולידה מפה עם חצים', audio: 'assets/audio/fact-continents-nails.m4a',
        text: 'הַיַּבָּשׁוֹת זָזוֹת גַּם עַכְשָׁו, לְאַט לְאַט, בַּמְּהִירוּת שֶׁבָּהּ גְּדֵלוֹת הַצִּפָּרְנַיִם.' },
      { id: 'continents-atlantic', image: 'assets/fact-continents-atlantic.svg', imageAlt: 'מפה של האוקיינוס האטלנטי, וחצים שמראים שהיבשות מתרחקות', audio: 'assets/audio/fact-continents-atlantic.m4a',
        text: 'כְּשֶׁאָמֶרִיקָה וְאַפְרִיקָה הִתְרַחֲקוּ, נִפְתַּח בֵּינֵיהֶן הָאוֹקְיָנוֹס הָאַטְלַנְטִי. הוּא מַמְשִׁיךְ לְהִתְרַחֵב גַּם הַיּוֹם!' }
    ]
  }
];
window.CONTINENTS = [
  { id: 'world', name: 'כָּל הָעוֹלָם', icon: '🌐' },
  { id: 'africa', name: 'אַפְרִיקָה', icon: '🌍' },
  { id: 'asia', name: 'אַסְיָה', icon: '🏯' },
  { id: 'europe', name: 'אֵירוֹפָּה', icon: '🏰' },
  { id: 'north-america', name: 'צְפוֹן אָמֶרִיקָה', icon: '🗽' },
  { id: 'south-america', name: 'דְּרוֹם אָמֶרִיקָה', icon: '⛰️' },
  { id: 'australia', name: 'אוֹסְטְרַלְיָה', icon: '🦘' }
];
