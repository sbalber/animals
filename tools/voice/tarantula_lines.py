"""The tarantula page, spoken: (phonemes with stress, plain text) per breath. 1201-1209 film, 1211-1216 cards, 1221-1225 game and greeting."""
D = {
'1201': [("ʃalˈom, metajlˈim!", "שלום מטיילים"), ("hajˈom nakˈiʁ mˈiʃehi ɡdolˈa, seʔiʁˈa, uktsˈat bajʃanˈit.", "היום נכיר מישהי גדולה שעירה וקצת ביישנית"), ("jˈeʃ lˈa ʃmonˈe ʁaɡlˈajim.", "יש לה שמונה רגליים"), ("ʔˈal tefaχadˈu! zˈot hataʁantˈula.", "אל תפחדו זאת הטרנטולה")],
'1202': [("hataʁantˈula lˈo joʃˈevet ʔˈal ʁˈeʃet.", "הטרנטולה לא יושבת על רשת"), ("hˈi χofˈeʁet lˈa bˈajit baʔadamˈa: meχilˈa ʔamukˈa.", "היא חופרת לה בית באדמה מחילה עמוקה"), ("bifnˈim hˈi tovˈa ʃatˈiaχ ʁˈaχ ʃˈel kuʁˈim.", "בפנים היא טווה שטיח רך של קורים")],
'1203': [("bejˈom χˈam baχˈuts, vehataʁantˈula nˈaχa babˈajit.", "ביום חם בחוץ והטרנטולה נחה בבית"), ("tsipˈoʁ ʔovˈeʁet, letaʔˈa ʔovˈeʁet.", "ציפור עוברת לטאה עוברת"), ("hˈi lˈo jotsˈet. hˈi meχakˈa lalˈajla.", "היא לא יוצאת היא מחכה ללילה")],
'1204': [("hiɡˈiʔa halˈajla!", "הגיע הלילה"), ("hataʁantˈula lˈo ʁoʔˈa tˈov,|lamʁˈot ʃejˈeʃ lˈa ʃmonˈe ʔejnˈajim.", "הטרנטולה לא רואה טוב|למרות שיש לה שמונה עיניים"), ("ʔavˈal hasʔaʁˈot ʃelˈa maʁɡiʃˈot kˈol ʁˈaʔad katˈan.", "אבל השערות שלה מרגישות כל רעד קטן"), ("hinˈe, mˈaʃehu zˈaz!", "הנה משהו זז")],
'1205': [("hˈop! hˈi tafsˈa tsʁatsˈaʁ.", "הופ היא תפסה צרצר"), ("hataʁantˈula ʔoχˈelet haʁbˈe χaʁakˈim,", "הטרנטולה אוכלת הרבה חרקים"), ("veχˈaχa hˈi ʔozˈeʁet latˈeva.", "וככה היא עוזרת לטבע")],
'1206': [("kʃehataʁantˈula ɡdelˈa, haʔˈoʁ ʃelˈa naʔasˈa katˈan midˈaj.", "כשהטרנטולה גדלה העור שלה נעשה קטן מדי"), ("ʔˈaz hˈi ʃoχˈevet ʔˈal haɡˈav,", "אז היא שוכבת על הגב"), ("vejotsˈet mimˈenu, kmˈo mibˈeɡed jaʃˈan.", "ויוצאת ממנו כמו מבגד ישן"), ("umitˈaχat, bˈeɡed χadˈaʃ vejafˈe!", "ומתחת בגד חדש ויפה")],
'1207': [("hamiʃpaχˈa ʃˈel hataʁantˈula ʔatikˈa meʔˈod.", "המשפחה של הטרנטולה עתיקה מאוד"), ("hˈi χajtˈa kvˈaʁ bimˈej hadinozˈaʔuʁim!", "היא חייתה כבר בימי הדינוזאורים"), ("kʃehajabaʃˈot nifʁedˈu, hataʁantˈulot nasʔˈu ʔalejhˈen,", "כשהיבשות נפרדו הטרנטולות נסעו עליהן"), ("kmˈo ʔˈal siʁˈot ɡdolˈot.", "כמו על סירות גדולות")],
'1208': [("hataʁantˈula maʔadifˈa livʁˈoaχ, velˈo laʁˈiv.", "הטרנטולה מעדיפה לברוח ולא לריב"), ("ʔˈim poɡʃˈim ʔotˈa batˈeva,", "אם פוגשים אותה בטבע"), ("mistaklˈim meʁaχˈok, velˈo noɡʔˈim.", "מסתכלים מרחוק ולא נוגעים"), ("ɡˈam hˈi ktsˈat mefaχˈedet meʔitˈanu!", "גם היא קצת מפחדת מאיתנו")],
'1209': [("habˈokeʁ bˈa, vehataʁantˈula χozˈeʁet lameχilˈa.", "הבוקר בא והטרנטולה חוזרת למחילה"), ("ʃmonˈe ʁaɡlˈajim niχnasˈot:", "שמונה רגליים נכנסות"), ("ʔaχˈat, ʃtˈajim, ʃalˈoʃ, ʔˈaʁba,", "אחת שתיים שלוש ארבע"), ("χamˈeʃ, ʃˈeʃ, ʃˈeva, ʃmonˈe!", "חמש שש שבע שמונה"), ("lehitʁaʔˈot, metajlˈim!", "להתראות מטיילים")],
'1211': [("leχˈol haʔakaviʃˈim jˈeʃ ʃmonˈe ʁaɡlˈajim.", "לכל העכבישים יש שמונה רגליים"), ("haʁaɡlˈajim ʃˈel hataʁantˈula ɡˈam seʔiʁˈot!", "הרגליים של הטרנטולה גם שעירות")],
'1212': [("hataʁantˈula ɡˈaʁa bimeχilˈa baʔadamˈa.", "הטרנטולה גרה במחילה באדמה"), ("hˈi meʁapˈedet ʔotˈa bekuʁˈim ʁakˈim.", "היא מרפדת אותה בקורים רכים")],
'1213': [("lataʁantˈula jˈeʃ ʃmonˈe ʔejnˈajim, ʔavˈal hˈi ʁoʔˈa χalˈaʃ.", "לטרנטולה יש שמונה עיניים אבל היא רואה חלש"), ("hasʔaʁˈot ʃelˈa maʁɡiʃˈot kˈol ʁˈaʔad.", "השערות שלה מרגישות כל רעד")],
'1214': [("kʃehataʁantˈula ɡdelˈa,", "כשהטרנטולה גדלה"), ("hˈi maχalifˈa ʔˈet haklipˈa ʃelˈa,", "היא מחליפה את הקליפה שלה"), ("kmˈo bˈeɡed katˈan midˈaj.", "כמו בגד קטן מדי")],
'1215': [("miʃpˈaχat hataʁantˈulot χajtˈa kvˈaʁ bimˈej hadinozˈaʔuʁim.", "משפחת הטרנטולות חייתה כבר בימי הדינוזאורים")],
'1216': [("bidʁˈom ʔamˈeʁika χajˈa hataʁantˈula haɡdolˈa baʔolˈam.", "בדרום אמריקה חיה הטרנטולה הגדולה בעולם"), ("hˈi ɡdolˈa kmˈo tsalˈaχat!", "היא גדולה כמו צלחת")],
# 1221 how to play; 1222 after the first two mazes; 1224 the end; 1225 the page's greeting
'1221': [("ʔizʁˈu lataʁantˈula lehaɡˈiʔa habˈajta.", "עזרו לטרנטולה להגיע הביתה"), ("hovˈilu ʔotˈa bameχilˈot.", "הובילו אותה במחילות")],
'1222': [("jˈofi! ʔaχʃˈav mavˈoχ ktsˈat jotˈeʁ ʔaʁˈoχ.", "יופי עכשיו מבוך קצת יותר ארוך"), ("metsujˈan! veʔaχʃˈav, hamavˈoχ haʔaχaʁˈon.", "מצוין ועכשיו המבוך האחרון")],
'1224': [("kˈol hakavˈod!", "כל הכבוד"), ("hataʁantˈula babˈajit!", "הטרנטולה בבית")],
'1225': [("zˈot hataʁantˈula, ʔakaviʃˈa ɡdolˈa veʔadinˈa!", "זאת הטרנטולה עכבישה גדולה ועדינה"), ("bˈoʔu natsˈits lameχilˈa ʃelˈa!", "בואו נציץ למחילה שלה")]}
