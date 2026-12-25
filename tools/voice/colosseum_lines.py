"""The Colosseum page, spoken: (phonemes with stress, plain text) per breath. 1401-1409 film, 1411-1416 cards, 1421-1426 game and greeting."""
D = {
'1401': [("ʃalˈom, metajlˈim!", "שלום מטיילים"), ("hiɡˈanu laʔˈiʁ ʁˈoma, beʔitˈalja.", "הגענו לעיר רומא באיטליה"), ("umˈa habinjˈan haʔaɡˈol vehaʔanakˈi hazˈe?", "ומה הבניין העגול והענקי הזה"), ("zˈe hakolosˈeʔum!", "זה הקולוסיאום")],
'1402': [("lifnˈej kimʔˈat ʔalpˈajim ʃanˈa,", "לפני כמעט אלפיים שנה"), ("hakejsˈaʁ ʃˈel ʁˈoma bikˈeʃ livnˈot ʔotˈo.", "הקיסר של רומא ביקש לבנות אותו"), ("ʔalfˈej ʔanaʃˈim ʔavdˈu beʔˈeʁeχ ʔˈeseʁ ʃanˈim.", "אלפי אנשים עבדו בערך עשר שנים"), ("hˈem banˈu beʔˈeven, bilvenˈim uvebetˈon.", "הם בנו באבן בלבנים ובבטון")],
'1403': [("bakˈiʁ jˈeʃ hamˈon kʃatˈot,", "בקיר יש המון קשתות"), ("zˈo lejˈad zˈo, vezˈo meʔˈal zˈo.", "זו ליד זו וזו מעל זו"), ("hakˈeʃet χazakˈa meʔˈod:", "הקשת חזקה מאוד"), ("hˈi maχazikˈa kˈiʁ kavˈed, veʔefʃˈaʁ laʔavˈoʁ mitˈaχat.", "היא מחזיקה קיר כבד ואפשר לעבור מתחת")],
'1404': [("bˈokeʁ ʃˈel χˈaɡ! kulˈam baʔˈim.", "בוקר של חג כולם באים"), ("haknisˈa beχinˈam, uleχˈol ʔeχˈad jˈeʃ kaʁtˈis ʔˈim mispˈaʁ.", "הכניסה בחינם ולכל אחד יש כרטיס עם מספר"), ("motsʔˈim ʔˈet hakˈeʃet ʔˈim ʔotˈo hamispˈaʁ,", "מוצאים את הקשת עם אותו המספר"), ("veniχnasˈim!", "ונכנסים")],
'1405': [("bifnˈim jˈeʃ makˈom laχamiʃˈim ʔˈelef ʔˈiʃ.", "בפנים יש מקום לחמישים אלף איש"), ("zˈe kmˈo ʔitstadjˈon kaduʁˈeɡel ɡadˈol!", "זה כמו אצטדיון כדורגל גדול"), ("jˈeʃ haʁbˈe madʁeɡˈot uftaχˈim,", "יש הרבה מדרגות ופתחים"), ("vekulˈam niχnasˈim vejotsʔˈim mahˈeʁ.", "וכולם נכנסים ויוצאים מהר")],
'1406': [("χˈam! ʔˈaz malaχˈim moʃχˈim baχavalˈim,", "חם אז מלחים מושכים בחבלים"), ("vefotχˈim meʔˈal hakahˈal bˈad ʔanakˈi.", "ופותחים מעל הקהל בד ענקי"), ("ʔˈejze jˈofi, ʔaχʃˈav jˈeʃ tsˈel!", "איזה יופי עכשיו יש צל")],
'1407': [("umitˈaχat laʁitspˈa mistatʁˈim misdeʁonˈot|umaʔalijˈot meʔˈets.", "ומתחת לרצפה מסתתרים מסדרונות|ומעליות מעץ"), ("ʔovdˈim mesovevˈim ɡalɡˈal,", "עובדים מסובבים גלגל"), ("vedˈelet niftˈaχat baʁitspˈa.", "ודלת נפתחת ברצפה"), ("ufitʔˈom mofˈija ʔˈal habamˈa ʔˈets ʃalˈem!", "ופתאום מופיע על הבמה עץ שלם")],
'1408': [("hajˈu ʃˈam ɡˈam kʁavˈot kaʃˈim,", "היו שם גם קרבות קשים"), ("vehajˈom kvˈaʁ lˈo ʔosˈim dvaʁˈim kaʔˈele.", "והיום כבר לא עושים דברים כאלה"), ("hajˈom habinjˈan ʃakˈet,", "היום הבניין שקט"), ("χelˈek mehaʔavanˈim naflˈu,", "חלק מהאבנים נפלו"), ("umiljonˈej ʔanaʃˈim baʔˈim liʁʔˈot ʔotˈo.", "ומיליוני אנשים באים לראות אותו")],
'1409': [("bapˈaʔam habaʔˈa ʃetiʁʔˈu kˈeʃet,", "בפעם הבאה שתראו קשת"), ("χapsˈu ʔˈet haʔˈeven ʃelemˈala, baʔˈemtsa.", "חפשו את האבן שלמעלה באמצע"), ("hˈi nikʁˈet ʔˈeven haʁˈoʃ!", "היא נקראת אבן הראש"), ("lehitʁaʔˈot, metajlˈim!", "להתראות מטיילים")],
'1411': [("hakolosˈeʔum nivnˈa beʁˈoma lifnˈej kimʔˈat ʔalpˈajim ʃanˈa.", "הקולוסיאום נבנה ברומא לפני כמעט אלפיים שנה")],
'1412': [("bakolosˈeʔum jaʃvˈu χamiʃˈim ʔˈelef ʔˈiʃ,", "בקולוסיאום ישבו חמישים אלף איש"), ("kmˈo beʔitstadjˈon ɡadˈol.", "כמו באצטדיון גדול")],
'1413': [("haknisˈa hajtˈa beχinˈam.", "הכניסה הייתה בחינם"), ("ʔˈal hakaʁtˈis hajˈa mispˈaʁ,", "על הכרטיס היה מספר"), ("umeʔˈal hakˈeʃet hajˈa ʔotˈo hamispˈaʁ.", "ומעל הקשת היה אותו המספר")],
'1414': [("bejˈom χˈam, malaχˈim patχˈu meʔˈal hakahˈal bˈad ʔanakˈi,", "ביום חם מלחים פתחו מעל הקהל בד ענקי"), ("kedˈej laʔasˈot tsˈel.", "כדי לעשות צל")],
'1415': [("mitˈaχat laʁitspˈa hajˈu maʔalijˈot meʔˈets,", "מתחת לרצפה היו מעליות מעץ"), ("udlatˈot sodijˈot.", "ודלתות סודיות")],
'1416': [("haʔˈeven ʃebeʔˈemtsa hakˈeʃet,", "האבן שבאמצע הקשת"), ("nikʁˈet ʔˈeven haʁˈoʃ.", "נקראת אבן הראש")],
# 1421 how to play; 1422 the three pictures; 1425 the end; 1426 the page's greeting
'1421': [("haʃlˈimu ʔˈet hapsejfˈas, kmˈo bamaʁʔˈa.", "השלימו את הפסיפס כמו במראה"), ("baχaʁˈu ʔˈeven, velaχatsˈu ʔˈal hamakˈom ʃelˈa.", "בחרו אבן ולחצו על המקום שלה")],
'1422': [("ʔˈejze jˈofi, zˈe dˈaɡ!", "איזה יופי זה דג"), ("ʔˈejze jˈofi, zˈe pˈeʁaχ!", "איזה יופי זה פרח"), ("ʔˈejze jˈofi, zˈe χatˈul!", "איזה יופי זה חתול")],
'1425': [("kˈol hakavˈod!", "כל הכבוד"), ("ʔatˈem ʔomanˈim ʃˈel psejfˈas!", "אתם אמנים של פסיפס")],
'1426': [("zˈe hakolosˈeʔum, habinjˈan haʔanakˈi ʃˈel ʁˈoma!", "זה הקולוסיאום הבניין הענקי של רומא"), ("bˈoʔu niʁʔˈe mˈa jˈeʃ bifnˈim!", "בואו נראה מה יש בפנים")]}
