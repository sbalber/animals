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
    intro: 'זֶה הַגָּמָל. אֶפְשָׁר לִבְחֹר סִרְטוֹנִים, פָּאזֶל, אוֹ הֲיָדַעְתָּ.',
    video: { title: 'הַמַּסָּע הַמֻּפְלָא שֶׁל הַגָּמָל', duration: '2.5–3 דַּקּוֹת', src: null },
    puzzle: { title: 'פָּאזֶל הַגָּמָל', image: 'assets/camel-puzzle.svg', width: 1200, height: 900, cols: 6, rows: 5 },
    facts: [
      { id: 'humps', image: 'assets/fact-humps.svg', imageAlt: 'גמל עם דבשת אחת וגמל עם שתי דבשות', audio: null,
        text: 'יֵשׁ גְּמַלִּים עִם דַּבֶּשֶׁת אַחַת וְיֵשׁ גְּמַלִּים עִם שְׁתֵּי דַּבָּשׁוֹת. גְּמַלִּים עִם דַּבֶּשֶׁת אַחַת חַיִּים בְּעִקָּר בְּאַפְרִיקָה וּבַמִּזְרָח הַתִּיכוֹן. גְּמַלִּים עִם שְׁתֵּי דַּבָּשׁוֹת חַיִּים בְּעִקָּר בְּמֶרְכַּז אַסְיָה.' },
      { id: 'hump', image: 'assets/fact-hump.svg', imageAlt: 'גמל שהשומן בדבשת שלו מסומן, וטיפת מים מחוקה', audio: null,
        text: 'בַּדַּבֶּשֶׁת שֶׁל הַגָּמָל אֵין מַיִם! הַגָּמָל אוֹגֵר בָּהּ שֻׁמָּן.' },
      { id: 'eyelashes', image: 'assets/fact-eyelashes.svg', imageAlt: 'עין של גמל עם ריסים ארוכים וגרגירי חול', audio: null,
        text: 'לַגָּמָל יֵשׁ רִיסִים אֲרֻכִּים. הֵם מְגִנִּים עַל עֵינָיו מִפְּנֵי הַחוֹל.' },
      { id: 'feet', image: 'assets/fact-feet.svg', imageAlt: 'כף רגל רחבה של גמל על החול', audio: null,
        text: 'לַגָּמָל יֵשׁ כַּפּוֹת רַגְלַיִם רְחָבוֹת. הֵן עוֹזְרוֹת לוֹ לָלֶכֶת עַל הַחוֹל.' },
      { id: 'water', image: 'assets/fact-water.svg', imageAlt: 'גמל במדבר ליד בריכת מים קטנה', audio: null,
        text: 'הַגָּמָל יָכוֹל לִחְיוֹת זְמַן רַב בְּלִי לִשְׁתּוֹת מַיִם. גּוּפוֹ מֻתְאָם לְחַיִּים בַּמִּדְבָּר.' },
      { id: 'llama', image: 'assets/fact-llama.svg', imageAlt: 'למה לבנה על רקע הרים', audio: null,
        text: 'הַלָּמָה הִיא קְרוֹבַת מִשְׁפָּחָה שֶׁל הַגָּמָל! הִיא חַיָּה בִּדְרוֹם אָמֶרִיקָה, וְאֵין לָהּ דַּבֶּשֶׁת.' }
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
