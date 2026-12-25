"""The jaguar page, spoken: (phonemes with stress, plain text) per breath. 1101-1109 film, 1111-1116 cards, 1121-1129 game and greeting."""
D = {
'1101': [("ʃalˈom, metajlˈim!", "שלום מטיילים"), ("hajˈom ʔanˈaχnu bejaʔaʁˈot haɡˈeʃem ʃˈel ʔamˈeʁika.", "היום אנחנו ביערות הגשם של אמריקה"), ("mˈiʃehu mistatˈeʁ bˈejn haʔalˈim.", "מישהו מסתתר בין העלים"), ("hˈu ɡadˈol, hˈu χazˈak, vehˈu malˈe ktamˈim.", "הוא גדול הוא חזק והוא מלא כתמים"), ("zˈe hajaɡuʔˈaʁ!", "זה היגואר")],
'1102': [("beʔamˈeʁika, ʔˈejn χatˈul ɡadˈol kmˈo hajaɡuʔˈaʁ.", "באמריקה אין חתול גדול כמו היגואר"), ("beχˈol haʔolˈam,", "בכל העולם"), ("ʁˈak hanamˈeʁ vehaʔaʁjˈe ɡdolˈim mimˈenu.", "רק הנמר והאריה גדולים ממנו")],
'1103': [("lifnˈej zmˈan ʁˈav, haʔavˈot ʃelˈo χˈaju beʔˈasja.", "לפני זמן רב האבות שלו חיו באסיה"), ("hajˈa kˈaʁ meʔˈod,", "היה קר מאוד"), ("uvˈejn ʔˈasja leʔamˈeʁika hajˈa ɡˈeʃeʁ ʃˈel ʔadamˈa.", "ובין אסיה לאמריקה היה גשר של אדמה"), ("hˈem halχˈu, vehalχˈu, veʔavʁˈu ʔˈet haɡˈeʃeʁ.", "הם הלכו והלכו ועברו את הגשר")],
'1104': [("ʁˈeɡa, haɡˈeʃeʁ hazˈe mukˈaʁ lˈanu!", "רגע הגשר הזה מוכר לנו"), ("ɡˈam ʔavˈot haɡamˈal ʔavʁˈu ʃˈam,|ʔavˈal latsˈad haʃenˈi:", "גם אבות הגמל עברו שם|אבל לצד השני"), ("meʔamˈeʁika leʔˈasja.", "מאמריקה לאסיה"), ("ʃalˈom, ɡamˈal! ʃalˈom, jaɡuʔˈaʁ!", "שלום גמל שלום יגואר")],
'1105': [("lajaɡuʔˈaʁ jˈeʃ ktamˈim kmˈo pʁaχˈim,", "ליגואר יש כתמים כמו פרחים"), ("uvetoχˈam nekudˈot ktanˈot.", "ובתוכם נקודות קטנות"), ("leχˈol jaɡuʔˈaʁ jˈeʃ ktamˈim ʔaχeʁˈim, ʁˈak ʃelˈo.", "לכל יגואר יש כתמים אחרים רק שלו"), ("bˈejn haʔˈoʁ vehatsˈel ʃˈel hajˈaʔaʁ,", "בין האור והצל של היער"), ("kaʃˈe meʔˈod liʁʔˈot ʔotˈo.", "קשה מאוד לראות אותו")],
'1106': [("ʁˈov haχatulˈim lˈo ʔohavˈim mˈajim.", "רוב החתולים לא אוהבים מים"), ("ʔavˈal hajaɡuʔˈaʁ ʔohˈev mˈajim!", "אבל היגואר אוהב מים"), ("hˈu soχˈe metsujˈan,", "הוא שוחה מצוין"), ("χotsˈe nehaʁˈot, vetofˈes daɡˈim.", "חוצה נהרות ותופס דגים")],
'1107': [("ʔˈima jaɡuʔaʁˈit ʃomˈeʁet ʔˈal haɡuʁˈim|beʔˈeʁeχ ʃanˈa vaχˈetsi.", "אימא יגוארית שומרת על הגורים|בערך שנה וחצי"), ("velifʔamˈim ʃnatˈajim.", "ולפעמים שנתיים"), ("hˈi melamˈedet ʔotˈam lehitɡanˈev beʃˈeket.", "היא מלמדת אותם להתגנב בשקט"), ("kimʔˈat beʃˈeket.", "כמעט בשקט")],
'1108': [("jˈeʃ ɡˈam jaɡuʔˈaʁim ʃχoʁˈim!", "יש גם יגוארים שחורים"), ("veʔˈim mistaklˈim tˈov beʔˈoʁ haʃˈemeʃ,", "ואם מסתכלים טוב באור השמש"), ("ʁoʔˈim ʃeɡˈam lahˈem jˈeʃ ktamˈim.", "רואים שגם להם יש כתמים")],
'1109': [("hajaɡuʔˈaʁ tsaʁˈiχ jˈaʔaʁ ɡadˈol venahˈaʁ nakˈi.", "היגואר צריך יער גדול ונהר נקי"), ("kʃeʃomʁˈim ʔˈal hajˈaʔaʁ, ʃomʁˈim ɡˈam ʔalˈav.", "כששומרים על היער שומרים גם עליו"), ("lehitʁaʔˈot, metajlˈim!", "להתראות מטיילים"), ("ulχˈu beʃˈeket, beʃˈeket.", "ולכו בשקט בשקט")],
'1111': [("beʔamˈeʁika, ʔˈejn χatˈul ɡadˈol kmˈo hajaɡuʔˈaʁ.", "באמריקה אין חתול גדול כמו היגואר")],
'1112': [("haʔavˈot ʃˈel hajaɡuʔˈaʁ bˈaʔu meʔˈasja.", "האבות של היגואר באו מאסיה"), ("hˈem ʔavʁˈu leʔamˈeʁika ʔˈal ɡˈeʃeʁ ʃˈel ʔadamˈa.", "הם עברו לאמריקה על גשר של אדמה")],
'1113': [("leχˈol jaɡuʔˈaʁ jˈeʃ ktamˈim ʔaχeʁˈim, ʁˈak ʃelˈo.", "לכל יגואר יש כתמים אחרים רק שלו"), ("kmˈo tviʔˈat ʔetsbˈa!", "כמו טביעת אצבע")],
'1114': [("hajaɡuʔˈaʁ ʔohˈev mˈajim.", "היגואר אוהב מים"), ("hˈu soχˈe metsujˈan, vetofˈes daɡˈim.", "הוא שוחה מצוין ותופס דגים")],
'1115': [("jˈeʃ jaɡuʔˈaʁim ʃχoʁˈim.", "יש יגוארים שחורים"), ("ɡˈam lahˈem jˈeʃ ktamˈim,|ʔavˈal kaʃˈe liʁʔˈot ʔotˈam.", "גם להם יש כתמים|אבל קשה לראות אותם")],
'1116': [("ɡuʁˈej hajaɡuʔˈaʁ niʃʔaʁˈim ʔˈim ʔˈima|beʔˈeʁeχ ʃanˈa vaχˈetsi,", "גורי היגואר נשארים עם אימא|בערך שנה וחצי"), ("velomdˈim mimˈena latsˈud.", "ולומדים ממנה לצוד")],
# 1121 how to play; 1122 the six pairs; 1128 the end; 1129 the page's greeting
'1121': [("hifχˈu ʃnˈej klafˈim,", "הפכו שני קלפים"), ("umitsʔˈu ʃtˈej duɡmaʔˈot zehˈot.", "ומצאו שתי דוגמאות זהות")],
'1122': [("ʔˈele haktamˈim ʃˈel hajaɡuʔˈaʁ!", "אלה הכתמים של היגואר"), ("ʔˈele hapasˈim ʃˈel hazˈebʁa!", "אלה הפסים של הזברה"), ("ʔˈele hamiʃbetsˈot ʃˈel hadʒiʁˈafa!", "אלה המשבצות של הגירפה"), ("ʔˈele hapasˈim ʃˈel hatˈiɡʁis!", "אלה הפסים של הטיגריס"), ("ʔˈele hanekudˈot ʃˈel haχipuʃˈit!", "אלה הנקודות של החיפושית"), ("zˈot hanotsˈa ʃˈel hatavˈas!", "זאת הנוצה של הטווס")],
'1128': [("kˈol hakavˈod!", "כל הכבוד"), ("matsˈatem ʔˈet kˈol hazuɡˈot!", "מצאתם את כל הזוגות")],
'1129': [("zˈe hajaɡuʔˈaʁ, haχatˈul haɡadˈol ʃˈel ʔamˈeʁika!", "זה היגואר החתול הגדול של אמריקה"), ("bˈoʔu neχapˈes ʔotˈo bajˈaʔaʁ!", "בואו נחפש אותו ביער")]}
