"""The Temple page, spoken: (phonemes with stress, plain text) per breath. 1501-1509 film, 1511-1516 cards, 1521-1526 game and greeting."""
D = {
'1501': [("ʃalˈom, metajlˈim!", "שלום מטיילים"), ("hajˈom naχazˈoʁ ʔaχˈoʁa bazmˈan,", "היום נחזור אחורה בזמן"), ("ʔalpˈajim ʃanˈa, liʁuʃalˈajim.", "אלפיים שנה לירושלים"), ("miʃpaχˈa ʔaχˈat jotsˈet ladˈeʁeχ. leʔˈan?", "משפחה אחת יוצאת לדרך לאן"), ("levˈejt hamikdˈaʃ!", "לבית המקדש")],
'1502': [("batanˈaχ katˈuv, ʃeʃlomˈo hamˈeleχ", "בתנך כתוב ששלמה המלך"), ("banˈa biʁuʃalˈajim ʔˈet bˈejt hamikdˈaʃ haʁiʃˈon.", "בנה בירושלים את בית המקדש הראשון"), ("habˈajit hazˈe neχʁˈav.", "הבית הזה נחרב"), ("veʔaχaʁˈej ʃanˈim, haʔˈam χazˈaʁ uvanˈa ʔˈet habˈajit haʃenˈi.", "ואחרי שנים העם חזר ובנה את הבית השני")],
'1503': [("ʔaχˈaʁ kˈaχ bˈa hamˈeleχ hoʁdˈos,", "אחר כך בא המלך הורדוס"), ("vehiɡdˈil ʔotˈo meʔˈod.", "והגדיל אותו מאוד"), ("banˈu kiʁˈot ʔanakijˈim,", "בנו קירות ענקיים"), ("veʔavanˈim kvedˈot jotˈeʁ mipˈil!", "ואבנים כבדות יותר מפיל"), ("habˈajit hajˈa lavˈan, vehivʁˈik baʃˈemeʃ.", "הבית היה לבן והבריק בשמש")],
'1504': [("ʃalˈoʃ peʔamˈim beʃanˈa,", "שלוש פעמים בשנה"), ("bepˈesaχ, beʃavuʔˈot uvesukˈot,", "בפסח בשבועות ובסוכות"), ("ʔalˈu ʔanaʃˈim liʁuʃalˈajim.", "עלו אנשים לירושלים"), ("hˈem bˈaʔu mikaʁˈov umeʁaχˈok,", "הם באו מקרוב ומרחוק"), ("baʁˈeɡel, veʃˈaʁu badˈeʁeχ.", "ברגל ושרו בדרך")],
'1505': [("hiɡˈanu! ʃomʔˈim?", "הגענו שומעים"), ("halvijˈim ʔomdˈim, ʃaʁˈim umenaɡnˈim.", "הלוויים עומדים שרים ומנגנים"), ("jˈeʃ nevalˈim, kinoʁˈot umtsiltˈajim.", "יש נבלים כינורות ומצלתיים"), ("veɡˈam χatsotsʁˈot!", "וגם חצוצרות")],
'1506': [("betˈoχ habˈajit ʔamdˈa menoʁˈa mizahˈav,", "בתוך הבית עמדה מנורה מזהב"), ("ʔˈim ʃivʔˈa kanˈim.", "עם שבעה קנים"), ("hˈi natnˈa ʔˈoʁ χˈam vejafˈe.", "היא נתנה אור חם ויפה"), ("hajˈom hˈi hasˈemel ʃˈel medinˈat jisʁaʔˈel!", "היום היא הסמל של מדינת ישראל")],
'1507': [("lifnˈej kimʔˈat ʔalpˈajim ʃanˈa,", "לפני כמעט אלפיים שנה"), ("haʁomaʔˈim heχʁˈivu ʔˈet bˈejt hamikdˈaʃ.", "הרומאים החריבו את בית המקדש"), ("zˈe hajˈa ʔatsˈuv meʔˈod.", "זה היה עצוב מאוד"), ("ʔavˈal ʔanaʃˈim lˈo ʃaχeχˈu ʔotˈo,", "אבל אנשים לא שכחו אותו"), ("umesapʁˈim ʔalˈav ʔˈad hajˈom.", "ומספרים עליו עד היום")],
'1508': [("veχelˈek mehakˈiʁ haɡadˈol niʃʔˈaʁ ʔˈad hajˈom!", "וחלק מהקיר הגדול נשאר עד היום"), ("koʁʔˈim lˈo hakˈotel hamaʔaʁavˈi.", "קוראים לו הכותל המערבי"), ("ʔanaʃˈim baʔˈim ʔelˈav mikˈol haʔolˈam,", "אנשים באים אליו מכל העולם"), ("vesamˈim ptakˈim ktanˈim bˈejn haʔavanˈim.", "ושמים פתקים קטנים בין האבנים")],
'1509': [("mˈa hajˈitem kotvˈim befˈetek katˈan?", "מה הייתם כותבים בפתק קטן"), ("miʃʔalˈa tovˈa?", "משאלה טובה"), ("lehitʁaʔˈot, metajlˈim,", "להתראות מטיילים"), ("veʃalˈom miʁuʃalˈajim!", "ושלום מירושלים")],
'1511': [("batanˈaχ katˈuv, ʃeʃlomˈo hamˈeleχ", "בתנך כתוב ששלמה המלך"), ("banˈa biʁuʃalˈajim ʔˈet bˈejt hamikdˈaʃ haʁiʃˈon.", "בנה בירושלים את בית המקדש הראשון")],
'1512': [("hamˈeleχ hoʁdˈos hiɡdˈil ʔˈet bˈejt hamikdˈaʃ haʃenˈi,", "המלך הורדוס הגדיל את בית המקדש השני"), ("vehikˈif ʔotˈo bekiʁˈot ʔanakijˈim.", "והקיף אותו בקירות ענקיים")],
'1513': [("ʃalˈoʃ peʔamˈim beʃanˈa ʔalˈu ʔanaʃˈim liʁuʃalˈajim:", "שלוש פעמים בשנה עלו אנשים לירושלים"), ("bepˈesaχ, beʃavuʔˈot uvesukˈot.", "בפסח בשבועות ובסוכות")],
'1514': [("bevˈejt hamikdˈaʃ halvijˈim ʃˈaʁu,", "בבית המקדש הלוויים שרו"), ("veniɡnˈu binevalˈim uveχinoʁˈot.", "וניגנו בנבלים ובכינורות")],
'1515': [("bamenoʁˈa ʃˈel bˈejt hamikdˈaʃ hajˈu ʃivʔˈa kanˈim.", "במנורה של בית המקדש היו שבעה קנים"), ("hajˈom hˈi hasˈemel ʃˈel medinˈat jisʁaʔˈel.", "היום היא הסמל של מדינת ישראל")],
'1516': [("hakˈotel hamaʔaʁavˈi hˈu χelˈek mehakˈiʁ haɡadˈol,", "הכותל המערבי הוא חלק מהקיר הגדול"), ("ʃehikˈif ʔˈet hˈaʁ habˈajit.", "שהקיף את הר הבית")],
# 1521 how to play; 1522 your turn; 1523 once more; 1524 one more note; 1525 the end; 1526 the page's greeting
'1521': [("hakʃˈivu lamanɡinˈa,", "הקשיבו למנגינה"), ("venaɡnˈu ʔotˈa ʔaχaʁˈej halvijˈim.", "ונגנו אותה אחרי הלוויים")],
'1522': [("veʔaχʃˈav, ʔatˈem menaɡnˈim!", "ועכשיו אתם מנגנים")],
'1523': [("kimʔˈat! hakʃˈivu ʃˈuv.", "כמעט הקשיבו שוב")],
'1524': [("jafˈe meʔˈod! ʔˈod tslˈil ʔeχˈad.", "יפה מאוד עוד צליל אחד")],
'1525': [("kˈol hakavˈod!", "כל הכבוד"), ("niɡˈantem ʔˈim halvijˈim!", "ניגנתם עם הלוויים")],
'1526': [("zˈe bˈejt hamikdˈaʃ biʁuʃalˈajim, lifnˈej ʔalpˈajim ʃanˈa.", "זה בית המקדש בירושלים לפני אלפיים שנה"), ("bˈoʔu naʔalˈe ʔelˈav!", "בואו נעלה אליו")]}
