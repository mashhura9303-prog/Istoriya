import json, os, subprocess
SZ=[1080,1350]
def ph(f,cx,cy,w,h=820): return {"file":f,"cx":cx,"cy":cy,"w":w,"h":h}
N2="brand/retush/ref2_navy.jpg"; R3="brand/retush/ref3_exokg_r.jpg"; R5="brand/retush/ref5_maket_r.jpg"; R1="brand/retush/ref1_navy.jpg"
K={}
K["2026-12-02"]={
"uz":[
 {"photo":ph(N2,1000,1000,1400),"label":"ГИПЕРТОНИЯ","title":"Қон босими ҳақида билишингиз шарт бўлган фактлар","cta":"Варақланг →"},
 {"label":"МУАММО","title":"Гипертония — «жим қотил»","bullets":["Кўпинча ҳеч қандай белгисиз кечади","Дунёда 30–79 ёшли 1,4 млрд киши гипертонияга чалинган","Уларнинг 44% и бу ҳақда билмайди"],"conclusion":"Манба: ЖССТ, 2025"},
 {"label":"ESC 2024","title":"Қон босими зоналари","zones":[["Нормал","< 120/70"],["Кўтарилган","120–139 / 70–89"],["Гипертония","≥ 140/90"]],"conclusion":"«Кўтарилган» зона — эрта огоҳлантириш."},
 {"label":"САБАБЛАР","title":"Асосий хавф омиллари","bullets":["Ортиқча туз ва нотўғри овқатланиш","Кам ҳаракат ва ортиқча вазн","Чекиш ва алкоголь","Ирсият ва ёш"]},
 {"label":"АМАЛИЙ ТАВСИЯЛАР","title":"Нима қилиш керак?","steps":["Босимни мунтазам ўлчанг","Тузни кунига 5 г дан камайтиринг","Ҳафтасига 150–300 дақиқа фаол ҳаракат","Дорини ўзбошимчалик билан тўхтатманг"]},
 {"label":"ХУЛОСА","title":"Асосийси","statement":"Гипертонияни сезмаслик мумкин — лекин уни ўлчаб аниқлаш осон.","small":["Ташхис ва даволашни фақат шифокор белгилайди"]},
 {"photo":ph(R3,1150,780,1200),"label":"@MASHHURKARDIOLOG","title":"Босимингизни билинг","bullets":["Постни сақлаб қўйинг","Яқинларингизга юборинг"],"cta":"Консультация — Direct"},
 {"label":"МАНБАЛАР","title":"Илмий манбалар","small":["WHO — Hypertension fact sheet, 2025","2024 ESC Guidelines for the management of elevated blood pressure and hypertension","ESH position paper on home blood pressure monitoring, 2021","WHO — Salt reduction fact sheet","WHO guidelines on physical activity and sedentary behaviour, 2020"]}],
"ru":[
 {"photo":ph(N2,1000,1000,1400),"label":"ГИПЕРТОНИЯ","title":"Что нужно знать о давлении","cta":"Листайте →"},
 {"label":"ПРОБЛЕМА","title":"Гипертония — «тихий убийца»","bullets":["Часто протекает без симптомов","В мире 1,4 млрд людей 30–79 лет живут с гипертонией","44% из них не знают о болезни"],"conclusion":"Источник: ВОЗ, 2025"},
 {"label":"ESC 2024","title":"Зоны давления","zones":[["Нормальное","< 120/70"],["Повышенное","120–139 / 70–89"],["Гипертония","≥ 140/90"]],"conclusion":"«Повышенное» давление — ранний сигнал."},
 {"label":"ПРИЧИНЫ","title":"Главные факторы риска","bullets":["Избыток соли и нездоровое питание","Малоподвижность и лишний вес","Курение и алкоголь","Наследственность и возраст"]},
 {"label":"ПРАКТИЧЕСКИЕ СОВЕТЫ","title":"Что делать?","steps":["Регулярно измеряйте давление","Меньше 5 г соли в день","150–300 минут активности в неделю","Не отменяйте лекарства самостоятельно"]},
 {"label":"ВЫВОД","title":"Главное","statement":"Гипертонию можно не чувствовать — но её легко выявить измерением.","small":["Диагноз и лечение назначает только врач"]},
 {"photo":ph(R3,1150,780,1200),"label":"@MASHHURKARDIOLOG","title":"Знайте своё давление","bullets":["Сохраните пост","Отправьте близким"],"cta":"Консультация — Direct"},
 {"label":"ИСТОЧНИКИ","title":"Научные источники","small":["WHO — Hypertension fact sheet, 2025","2024 ESC Guidelines for the management of elevated blood pressure and hypertension","ESH position paper on home blood pressure monitoring, 2021","WHO — Salt reduction fact sheet","WHO guidelines on physical activity and sedentary behaviour, 2020"]}]}
K["2026-12-05"]={
"uz":[
 {"photo":ph(R5,900,1050,1350),"label":"ХОЛЕСТЕРИН","title":"Холестерин ҳақида 4 та нотўғри тушунча","cta":"Варақланг →"},
 {"label":"НЕГА БУ МУҲИМ?","title":"Холестерин белгисиз кечади","bullets":["Юқори холестерин кўпинча ҳеч нарса билан билинмайди","Уни фақат қон таҳлили орқали аниқлаш мумкин"]},
 {"label":"АФСОНА 1","title":"«Озғин одамда холестерин юқори бўлмайди»","statement":"Ҳақиқат: холестерин даражаси ирсиятга ҳам боғлиқ — вазни нормал одамда ҳам юқори бўлиши мумкин."},
 {"label":"АФСОНА 2","title":"«Холестерин нормал — демак хавф йўқ»","statement":"Ҳақиқат: Lp(a) каби ирсий омиллар ҳам хавфни оширади.","small":["ESC/EAS, 2025"]},
 {"label":"АФСОНА 3","title":"«БАД ва витаминлар холестеринни туширади»","statement":"Ҳақиқат: самараси исботланмаган БАД ва витаминлар тавсия этилмайди.","small":["ESC/EAS, 2025"]},
 {"label":"АФСОНА 4","title":"«Холестерин — фақат зарарли модда»","statement":"Ҳақиқат: холестерин организм учун зарур. Хавфли — юқори LDL («ёмон» холестерин).","small":["Мақсадли LDL даражаси хавфга қараб белгиланади (ESC/EAS)"]},
 {"photo":ph(R1,1300,500,1150,700),"label":"ХУЛОСА","title":"Липид спектрини текширинг","bullets":["Натижани шифокор билан муҳокама қилинг","Постни сақлаб қўйинг"],"cta":"Натижалар билан — Direct"},
 {"label":"МАНБАЛАР","title":"Илмий манбалар","small":["2025 Focused Update of the 2019 ESC/EAS Guidelines for the management of dyslipidaemias","2019 ESC/EAS Guidelines for the management of dyslipidaemias"]}],
"ru":[
 {"photo":ph(R5,900,1050,1350),"label":"ХОЛЕСТЕРИН","title":"4 мифа о холестерине","cta":"Листайте →"},
 {"label":"ПОЧЕМУ ЭТО ВАЖНО?","title":"Холестерин не болит","bullets":["Высокий холестерин часто никак не проявляется","Выявить его можно только анализом крови"]},
 {"label":"МИФ 1","title":"«У худых людей холестерин не бывает высоким»","statement":"Правда: уровень холестерина зависит и от наследственности — он может быть высоким и при нормальном весе."},
 {"label":"МИФ 2","title":"«Холестерин в норме — значит, риска нет»","statement":"Правда: наследственные факторы, например Lp(a), тоже повышают риск.","small":["ESC/EAS, 2025"]},
 {"label":"МИФ 3","title":"«БАДы и витамины снижают холестерин»","statement":"Правда: БАДы и витамины без доказанной пользы не рекомендуются.","small":["ESC/EAS, 2025"]},
 {"label":"МИФ 4","title":"«Холестерин — только вред»","statement":"Правда: холестерин необходим организму. Опасен высокий ЛПНП («плохой» холестерин).","small":["Целевой уровень ЛПНП зависит от риска (ESC/EAS)"]},
 {"photo":ph(R1,1300,500,1150,700),"label":"ВЫВОД","title":"Проверьте липидограмму","bullets":["Обсудите результат с врачом","Сохраните пост"],"cta":"С результатами — в Direct"},
 {"label":"ИСТОЧНИКИ","title":"Научные источники","small":["2025 Focused Update of the 2019 ESC/EAS Guidelines for the management of dyslipidaemias","2019 ESC/EAS Guidelines for the management of dyslipidaemias"]}]}
for day,langs in K.items():
    for lang,slides in langs.items():
        out=f"kontent/{day}/carousel" if lang=="uz" else f"kontent/{day}/ru/carousel"
        os.makedirs(out,exist_ok=True)
        for i,sp in enumerate(slides,1):
            sp["size"]=SZ; sp["slide"]=f"{i} / {len(slides)}"; sp.setdefault("ecg",False); sp.setdefault("title_size",68)
            json.dump(sp,open(f"{out}/{i}.json","w"),ensure_ascii=False,indent=1)
            subprocess.run(["python3","premium.py",f"{out}/{i}.json",f"{out}/{i}.jpg"],check=True)
