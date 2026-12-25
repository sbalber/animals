"""The rabbit page, spoken: (phonemes with stress, plain text) per breath. 1301-1309 film, 1311-1316 cards, 1321-1330 game and greeting."""
D = {
'1301': [("ʃalˈom, metajlˈim!", "שלום מטיילים"), ("tistaklˈu ʔˈal hadˈeʃe. ʁoʔˈim mˈaʃehu?", "תסתכלו על הדשא רואים משהו"), ("ʃtˈej ʔoznˈajim ʔaʁukˈot!", "שתי אוזניים ארוכות"), ("umitaχtejhˈen, ʔaʁnavˈon!", "ומתחתיהן ארנבון")],
'1302': [("lifnˈej χamiʃˈim vaχamiʃˈa miljˈon ʃanˈa,", "לפני חמישים וחמישה מיליון שנה"), ("χajtˈa bemonɡˈolja χajˈa ktanˈa, veʃmˈa ɡˈomfos.", "חייתה במונגוליה חיה קטנה ושמה גומפוס"), ("hajˈa lˈa zanˈav ɡadˈol,", "היה לה זנב גדול"), ("veʁaɡlˈajim ʔaχoʁijˈot ʔaʁukˈot.", "ורגליים אחוריות ארוכות"), ("kaniʁʔˈe ɡˈam hˈi kaftsˈa!", "כנראה גם היא קפצה")],
'1303': [("ʔavʁˈu miljonˈej ʃanˈim.", "עברו מיליוני שנים"), ("bamiʃpaχˈa hazˈot, hazanˈav naʔasˈa katsˈaʁ veʁˈaχ,", "במשפחה הזאת הזנב נעשה קצר ורך"), ("vehaʔoznˈajim ʔaʁukˈot.", "והאוזניים ארוכות"), ("vehakfitsˈa? hˈi niʃʔaʁˈa!", "והקפיצה היא נשארה")],
'1304': [("haʁbˈe ʔanaʃˈim χoʃvˈim ʃehaʔaʁnavˈon|hˈu kaʁˈov ʃˈel haʔaχbˈaʁ.", "הרבה אנשים חושבים שהארנבון|הוא קרוב של העכבר"), ("ʔavˈal lˈo!", "אבל לא"), ("meʔaχoʁˈej haʃinˈajim hakidmijˈot ʃelˈo,", "מאחורי השיניים הקדמיות שלו"), ("mistatʁˈot ʔˈod ʃtˈej ʃinˈajim ktanˈot. haftaʔˈa!", "מסתתרות עוד שתי שיניים קטנות הפתעה")],
'1305': [("haʔaʁnavonˈim ɡaʁˈim bejˈaχad, bimeχilˈot mitˈaχat laʔadamˈa.", "הארנבונים גרים ביחד במחילות מתחת לאדמה"), ("jˈeʃ ʃˈam χadaʁˈim, minhaʁˈot, vehaʁbˈe daltˈot jetsiʔˈa.", "יש שם חדרים מנהרות והרבה דלתות יציאה"), ("mamˈaʃ ʔˈiʁ ktanˈa!", "ממש עיר קטנה")],
'1306': [("haɡuʁˈim noladˈim blˈi paʁvˈa, uveʔejnˈajim ʔatsumˈot.", "הגורים נולדים בלי פרווה ובעיניים עצומות"), ("ʔˈima meʁapˈedet lahˈem kˈen ʁˈaχ, bapaʁvˈa ʃelˈa.", "אימא מרפדת להם קן רך בפרווה שלה"), ("hˈi baʔˈa lehanˈik, umijˈad holˈeχet,", "היא באה להניק ומיד הולכת"), ("kedˈej ʃeʔˈaf ʔeχˈad lˈo jeɡalˈe ʔˈet hakˈen.", "כדי שאף אחד לא יגלה את הקן")],
'1307': [("pitʔˈom mofˈija ʃuʔˈal!", "פתאום מופיע שועל"), ("ʔaʁnavˈon ʔeχˈad dofˈek baʁˈeɡel ʔˈal haʔadamˈa:", "ארנבון אחד דופק ברגל על האדמה"), ("bˈum! bˈum! bˈum!", "בום בום בום"), ("kulˈam ʃomʔˈim, veχulˈam ʁatsˈim habˈajta!", "כולם שומעים וכולם רצים הביתה")],
'1308': [("haʃinˈajim ʃˈel haʔaʁnavˈon ɡdelˈot kˈol haχajˈim.", "השיניים של הארנבון גדלות כל החיים"), ("hˈu ʔoχˈel haʁbˈe ʔˈesev, veχˈaχa hˈen niʃχakˈot,", "הוא אוכל הרבה עשב וככה הן נשחקות"), ("velˈo naʔasˈot ʔaʁukˈot midˈaj.", "ולא נעשות ארוכות מדי")],
'1309': [("ʔˈaz ʔˈeχ matsˈanu ʔˈet haʔaʁnavˈon?", "אז איך מצאנו את הארנבון"), ("lefˈi haʔoznˈajim!", "לפי האוזניים"), ("lehitʁaʔˈot, metajlˈim!", "להתראות מטיילים"), ("veʔaχʃˈav, kulˈam likpˈots!", "ועכשיו כולם לקפוץ")],
'1311': [("lifnˈej χamiʃˈim vaχamiʃˈa miljˈon ʃanˈa,", "לפני חמישים וחמישה מיליון שנה"), ("χˈaj bemonɡˈolja kaʁˈov kadˈum ʃˈel haʔaʁnavˈon.", "חי במונגוליה קרוב קדום של הארנבון"), ("kaniʁʔˈe ɡˈam hˈu kafˈats!", "כנראה גם הוא קפץ")],
'1312': [("haʔaʁnavˈon hˈu lˈo meχaʁsˈem.", "הארנבון הוא לא מכרסם"), ("meʔaχoʁˈej haʃinˈajim hakidmijˈot ʃelˈo,", "מאחורי השיניים הקדמיות שלו"), ("jˈeʃ ʔˈod ʃtˈej ʃinˈajim ktanˈot.", "יש עוד שתי שיניים קטנות")],
'1313': [("haʃinˈajim ʃˈel haʔaʁnavˈon ɡdelˈot kˈol haχajˈim.", "השיניים של הארנבון גדלות כל החיים")],
'1314': [("haʔaʁnavonˈim ɡaʁˈim bejˈaχad bimeχilˈot,", "הארנבונים גרים ביחד במחילות"), ("ʔˈim haʁbˈe χadaʁˈim vitsiʔˈot.", "עם הרבה חדרים ויציאות")],
'1315': [("kʃejˈeʃ sakanˈa, haʔaʁnavˈon dofˈek baʁˈeɡel ʔˈal haʔadamˈa,", "כשיש סכנה הארנבון דופק ברגל על האדמה"), ("umazhˈiʁ ʔˈet kulˈam.", "ומזהיר את כולם")],
'1316': [("ɡuʁˈej haʔaʁnavˈon noladˈim blˈi paʁvˈa,", "גורי הארנבון נולדים בלי פרווה"), ("uveʔejnˈajim ʔatsumˈot.", "ובעיניים עצומות")],
# 1321 how to play; 1322 the six answers; 1328 once more; 1329 the end; 1330 the page's greeting
'1321': [("haʔaʁnavˈon ʃomˈeʔa mˈaʃehu!", "הארנבון שומע משהו"), ("laχatsˈu ʔˈal haʔoznˈajim, hakʃˈivu,", "לחצו על האוזניים הקשיבו"), ("uvaχaʁˈu: mˈi zˈe?", "ובחרו מי זה")],
'1322': [("naχˈon! zˈe haɡamˈal!", "נכון זה הגמל"), ("naχˈon! zˈe halivjatˈan!", "נכון זה הלוויתן"), ("naχˈon! zˈe hapinɡvˈin!", "נכון זה הפינגווין"), ("naχˈon! zˈe hadˈov!", "נכון זה הדוב"), ("naχˈon! zˈe hahipopotˈam!", "נכון זה ההיפופוטם"), ("naχˈon! zˈe haʔaʁnavˈon!", "נכון זה הארנבון")],
'1328': [("hakʃˈivu ʃˈuv, venasˈu ʔˈod pˈaʔam.", "הקשיבו שוב ונסו עוד פעם")],
'1329': [("kˈol hakavˈod!", "כל הכבוד"), ("jˈeʃ laχˈem ʔoznˈajim ʃˈel ʔaʁnavˈon!", "יש לכם אוזניים של ארנבון")],
'1330': [("zˈe haʔaʁnavˈon, ʔˈim haʔoznˈajim haʔaʁukˈot!", "זה הארנבון עם האוזניים הארוכות"), ("bˈoʔu nikpˈots ʔitˈo basadˈe!", "בואו נקפוץ איתו בשדה")]}
