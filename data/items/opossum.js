'use strict';
window.ANIMALS.push({
  id: 'opossum',
  name: 'אוֹפּוֹסוּם',
  title: 'הָאוֹפּוֹסוּם',
  habitat: 'forest',
  image: 'assets/opossum.svg',
  imageAlt: 'איור של אימא אופוסום בלילה, ועל גבה גורים',
  call: { src: 'assets/audio/opossum-hello.m4a', label: 'מי זה? הקראה', note: 'זֶה הָאוֹפּוֹסוּם, חַיַּת הַכִּיס שֶׁל אָמֶרִיקָה! בּוֹאוּ נֵצֵא לְטַיֵּל אִתּוֹ בַּלַּיְלָה!' },
  video: { title: 'הָאוֹפּוֹסוּם שֶׁחָזַר הַבַּיְתָה', duration: 'כִּשְׁתֵּי דַּקּוֹת וָחֵצִי', credit: 'הקריינות נוצרה במחשב',
    sources: [
      { src: 'assets/video/opossum-film-3.webm', type: 'video/webm; codecs="vp8, vorbis"' },
      { src: 'assets/video/opossum-film-3.mp4', type: 'video/mp4; codecs="vp09.00.31.08, mp4a.40.2"' }
    ],
    poster: 'assets/video/opossum-film.jpg' },
  lamp: {
    title: 'פָּנָס בַּלַּיְלָה',
    icon: '🔦',
    total: 7,
    forest: 'assets/opossum-forest.svg',
    mother: 'assets/opossum-mother.svg',
    motherGlad: 'assets/opossum-mother-glad.svg',
    baby: 'assets/opossum-baby.svg',
    rider: 'assets/opossum-rider.svg',
    torch: 'assets/opossum-torch.svg',
    hide: 'assets/opossum-hide-#.svg',
    names: { leaves: 'עלים', nest: 'קן', hollow: 'גזע חלול', fern: 'שרך', rock: 'סלע', bush: 'שיח', mushroom: 'פטרייה', log: 'בול עץ', flowers: 'פרחים' },
    guest: 'assets/opossum-guest-#.svg',
    guests: { frog: 'צפרדע', snail: 'חילזון', ladybug: 'חיפושית', moth: 'פרפר לילה', cricket: 'צרצר' },
    say: 'הַגּוּרִים הִתְחַבְּאוּ בַּיַּעַר! הָזִיזוּ אֶת הָאוֹר, וְחַפְּשׂוּ אוֹתָם.',
    audio: 'assets/audio/opossum-lamp.m4a',
    words: ['גּוּר אֶחָד עַל הַגַּב!', 'שְׁנֵי גּוּרִים עַל הַגַּב!', 'שְׁלוֹשָׁה גּוּרִים עַל הַגַּב!', 'אַרְבָּעָה גּוּרִים עַל הַגַּב!', 'חֲמִשָּׁה גּוּרִים עַל הַגַּב!', 'שִׁשָּׁה גּוּרִים עַל הַגַּב!', 'שִׁבְעָה גּוּרִים עַל הַגַּב!'],
    wordsAudio: 'assets/audio/opossum-count-#.m4a',
    done: 'כָּל הַכָּבוֹד! כָּל הַגּוּרִים עַל הַגַּב שֶׁל אִמָּא!',
    doneAudio: 'assets/audio/opossum-done.m4a'
  },
  facts: [
    { id: 'opossum-kangaroo', image: 'assets/fact-opossum-kangaroo.svg', imageAlt: 'אופוסום וקנגורו זה ליד זה, ולכל אחד כיס', audio: 'assets/audio/fact-opossum-kangaroo.m4a',
      text: 'הָאוֹפּוֹסוּם וְהַקֶּנְגּוּרוּ הֵם קְרוֹבֵי מִשְׁפָּחָה. שְׁנֵיהֶם חַיּוֹת כִּיס!' },
    { id: 'opossum-bridge', image: 'assets/fact-opossum-bridge.svg', imageAlt: 'מפה להמחשה: גשר של אדמה בין צפון אמריקה לדרום אמריקה, ואופוסום הולך עליו צפונה', audio: 'assets/audio/fact-opossum-bridge.m4a',
      text: 'פַּעַם הָיָה יָם בֵּין צְפוֹן אָמֶרִיקָה לִדְרוֹם אָמֶרִיקָה. כְּשֶׁנּוֹצַר בֵּינֵיהֶן גֶּשֶׁר שֶׁל אֲדָמָה, הָאוֹפּוֹסוּם עָבַר צָפוֹנָה.' },
    { id: 'opossum-bee', image: 'assets/fact-opossum-bee.svg', imageAlt: 'גור אופוסום זעיר ליד דבורה באותו גודל', audio: 'assets/audio/fact-opossum-bee.m4a',
      text: 'גּוּר אוֹפּוֹסוּם נוֹלָד קָטָן כְּמוֹ דְּבוֹרָה. הוּא זוֹחֵל לַכִּיס שֶׁל אִמָּא, וְגָדֵל שָׁם.' },
    { id: 'opossum-back', image: 'assets/fact-opossum-back.svg', imageAlt: 'אימא אופוסום הולכת על ענף, ועל גבה שורה של גורים', audio: 'assets/audio/fact-opossum-back.m4a',
      text: 'כְּשֶׁהַגּוּרִים גְּדֵלִים, הֵם רוֹכְבִים עַל הַגַּב שֶׁל אִמָּא.' },
    { id: 'opossum-play', image: 'assets/fact-opossum-play.svg', imageAlt: 'אופוסום שוכב על הצד עם הלשון בחוץ, ושועל מביט בו', audio: 'assets/audio/fact-opossum-play.m4a',
      text: 'כְּשֶׁהָאוֹפּוֹסוּם נִבְהָל מְאוֹד, הוּא נוֹפֵל וְלֹא זָז. הַטּוֹרֵף חוֹשֵׁב שֶׁהוּא מֵת, וְהוֹלֵךְ לוֹ.' },
    { id: 'opossum-teeth', image: 'assets/fact-opossum-teeth.svg', imageAlt: 'אופוסום מחייך ומראה הרבה שיניים קטנות', audio: 'assets/audio/fact-opossum-teeth.m4a',
      text: 'לָאוֹפּוֹסוּם יֵשׁ חֲמִשִּׁים שִׁנַּיִם!' }
  ]
});
