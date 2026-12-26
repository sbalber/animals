'use strict';
window.PLACES.push({
  id: 'colosseum',
  name: 'קוֹלוֹסֵיאוּם',
  title: 'הַקּוֹלוֹסֵיאוּם',
  continent: 'europe',
  image: 'assets/colosseum.svg',
  imageAlt: 'איור של הקולוסיאום ברומא, וחתול יושב לפניו',
  call: { src: 'assets/audio/colosseum-hello.m4a', label: 'מה זה? הקראה', note: 'זֶה הַקּוֹלוֹסֵיאוּם, הַבִּנְיָן הָעֲנָקִי שֶׁל רוֹמָא! בּוֹאוּ נִרְאֶה מָה יֵשׁ בִּפְנִים!' },
  video: { title: 'יוֹם בַּקּוֹלוֹסֵיאוּם', duration: 'כִּשְׁתֵּי דַּקּוֹת וָחֵצִי', credit: 'הקריינות נוצרה במחשב',
    sources: [
      { src: 'assets/video/colosseum-film-3.webm', type: 'video/webm; codecs="vp8, vorbis"' },
      { src: 'assets/video/colosseum-film-3.mp4', type: 'video/mp4; codecs="vp09.00.31.08, mp4a.40.2"' }
    ],
    poster: 'assets/video/colosseum-film.jpg' },
  mosaic: {
    title: 'הַפְּסֵיפָס',
    icon: '🎨',
    total: 3,
    say: 'הַשְׁלִימוּ אֶת הַפְּסֵיפָס, כְּמוֹ בְּמַרְאָה. בַּחֲרוּ אֶבֶן, וְלַחֲצוּ עַל הַמָּקוֹם שֶׁלָּהּ.',
    audio: 'assets/audio/colosseum-mosaic.m4a',
    pictures: ['fish', 'flower', 'cat'],
    words: ['אֵיזֶה יֹפִי, זֶה דָּג!', 'אֵיזֶה יֹפִי, זֶה פֶּרַח!', 'אֵיזֶה יֹפִי, זֶה חָתוּל!'],
    wordsAudio: 'assets/audio/colosseum-picture-#.m4a',
    done: 'כָּל הַכָּבוֹד! אַתֶּם אֳמָנִים שֶׁל פְּסֵיפָס!',
    doneAudio: 'assets/audio/colosseum-done.m4a'
  },
  facts: [
    { id: 'colosseum-old', image: 'assets/fact-colosseum-old.svg', imageAlt: 'הקולוסיאום בבנייה, עם מנוף עץ ופועלים', audio: 'assets/audio/fact-colosseum-old.m4a',
      text: 'הַקּוֹלוֹסֵיאוּם נִבְנָה בְּרוֹמָא לִפְנֵי כִּמְעַט אַלְפַּיִם שָׁנָה.' },
    { id: 'colosseum-seats', image: 'assets/fact-colosseum-seats.svg', imageAlt: 'הקולוסיאום מבפנים, מלא באנשים', audio: 'assets/audio/fact-colosseum-seats.m4a',
      text: 'בַּקּוֹלוֹסֵיאוּם יָשְׁבוּ חֲמִשִּׁים אֶלֶף אִישׁ, כְּמוֹ בְּאִצְטַדְיוֹן גָּדוֹל.' },
    { id: 'colosseum-ticket', image: 'assets/fact-colosseum-ticket.svg', imageAlt: 'יד מחזיקה כרטיס מחרס עם מספר רומי, מול קשת עם אותו מספר', audio: 'assets/audio/fact-colosseum-ticket.m4a',
      text: 'הַכְּנִיסָה הָיְתָה בְּחִנָּם. עַל הַכַּרְטִיס הָיָה מִסְפָּר, וּמֵעַל הַקֶּשֶׁת הָיָה אוֹתוֹ הַמִּסְפָּר.' },
    { id: 'colosseum-shade', image: 'assets/fact-colosseum-shade.svg', imageAlt: 'מלחים מושכים בחבלים, ובד גדול נפתח מעל הקהל', audio: 'assets/audio/fact-colosseum-shade.m4a',
      text: 'בְּיוֹם חַם מַלָּחִים פָּתְחוּ מֵעַל הַקָּהָל בַּד עֲנָקִי, כְּדֵי לַעֲשׂוֹת צֵל.' },
    { id: 'colosseum-lift', image: 'assets/fact-colosseum-lift.svg', imageAlt: 'חתך מתחת לרצפה: עובדים מסובבים גלגל, ומעלית עולה', audio: 'assets/audio/fact-colosseum-lift.m4a',
      text: 'מִתַּחַת לָרִצְפָּה הָיוּ מַעֲלִיּוֹת מֵעֵץ וּדְלָתוֹת סוֹדִיּוֹת.' },
    { id: 'colosseum-arch', image: 'assets/fact-colosseum-arch.svg', imageAlt: 'קשת מאבנים, ואבן הראש שבאמצע מודגשת', audio: 'assets/audio/fact-colosseum-arch.m4a',
      text: 'הָאֶבֶן שֶׁבְּאֶמְצַע הַקֶּשֶׁת נִקְרֵאת אֶבֶן הָרֹאשׁ.' }
  ]
});
