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
