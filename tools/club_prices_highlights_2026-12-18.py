# Цены из хайлайтов Instagram залов («Прайс», «Narxlar», «Цены»), сняты 18.12.2026.
# Не подтверждены клубом (без byClub): в priceNote — откуда и примерная дата хайлайта.
# Залы, где уже есть цены с byClub, не трогаем.
import json, datetime
P = "src/data/gyms.json"; D = "2026-12-18"; TODAY = datetime.date(2026, 12, 18)
RU_M = ["января","февраля","марта","апреля","мая","июня","июля","августа","сентября","октября","ноября","декабря"]
UZ_M = ["yanvar","fevral","mart","aprel","may","iyun","iyul","avgust","sentabr","oktabr","noyabr","dekabr"]
def L(ru, uz): return {"ru": ru, "uz": uz}
M = ("мужчины", "erkaklar"); W = ("женщины", "ayollar")

def note_for(weeks, extra=None):
    d = TODAY - datetime.timedelta(weeks=weeks)
    ru = f"Цены из прайса клуба в Instagram (опубликован около {RU_M[d.month-1]} {d.year}) — могли измениться, уточняйте у клуба."
    uz = f"Narxlar klubning Instagram'idagi prays-varaqdan ({d.year}-yil {UZ_M[d.month-1]} atrofida) — oʻzgargan boʻlishi mumkin, klubdan aniqlang."
    if extra: ru += " " + extra[0]; uz += " " + extra[1]
    return L(ru, uz)

G = {}  # slug -> (highlight_id, weeks, prices[(kind, amount, note)], extra_note, hours)
def add(slugs, hid, weeks, prices, extra=None, hours=None):
    for s in slugs: G[s] = (hid, weeks, prices, extra, hours)
def h(code, ru, uz, o, c): return {"code": code, "days": L(ru, uz), "open": o, "close": c}
DAILY = lambda o, c: [h("Mo-Su", "ежедневно", "har kuni", o, c)]
MOSA = lambda o, c: [h("Mo-Sa", "пн–сб", "du–sha", o, c)]

add(["fitmax-yashnobod"], "fitmaxfc", 10, [
 ("single", 50000, None), ("pack", 400000, ("мужчины, 12 посещений в месяц", "erkaklar, oyiga 12 marta")),
 ("month", 470000, ("мужчины, безлимит", "erkaklar, cheksiz")), ("pack", 300000, ("женщины, 12 посещений в месяц", "ayollar, oyiga 12 marta")),
 ("month", 370000, ("женщины, безлимит", "ayollar, cheksiz")), ("trainer", 800000, ("12 тренировок", "12 mashgʻulot"))])
add(["power-fitness-chilonzor"], "powerfitness__club", 13, [
 ("single", 100000, None), ("month_day", 680000, M), ("month", 820000, ("мужчины, VIP", "erkaklar, VIP")),
 ("month_day", 490000, W), ("month", 580000, ("женщины, VIP", "ayollar, VIP"))])
add(["power-fitness-na-sadika-azimova"], "powerfitness__club", 12, [
 ("single", 300000, None), ("month_day", 1270000, M), ("month", 1650000, ("мужчины, VIP", "erkaklar, VIP")),
 ("month_day", 1150000, W), ("month", 1650000, ("женщины, VIP", "ayollar, VIP")),
 ("pack", 1200000, ("групповые, 12 занятий", "guruh, 12 mashgʻulot"))], ("Цены филиала у Ц-1.", "C-1 filiali narxlari."))
add(["power-fitness-extreme-club"], "powerfitness__club", 7, [
 ("month", 695000, M), ("month", 795000, ("мужчины, VIP", "erkaklar, VIP")), ("month", 495000, W), ("month", 595000, ("женщины, VIP", "ayollar, VIP")),
 ("3m", 1670000, M), ("3m", 1190000, W), ("6m", 2710000, M), ("6m", 1930000, W), ("year", 4590000, M), ("year", 3270000, W)])
add(["alpha-sport-samarkand"], "alpha_sport_gym_samarkand", 18, [
 ("month", 450000, ("мужчины, через день", "erkaklar, kunora")), ("month", 550000, ("мужчины, каждый день", "erkaklar, har kuni")),
 ("month", 350000, ("женщины, через день", "ayollar, kunora")), ("month", 400000, ("женщины, каждый день", "ayollar, har kuni")),
 ("3m", 1000000, ("мужчины, через день", "erkaklar, kunora")), ("6m", 1800000, ("мужчины, через день", "erkaklar, kunora")),
 ("year", 3000000, ("мужчины, через день", "erkaklar, kunora")), ("year", 2000000, ("женщины, через день", "ayollar, kunora")),
 ("trainer", 600000, ("12 тренировок", "12 mashgʻulot"))], hours=DAILY("06:00", "23:00"))
add(["arya-fitness-samarkand"], "arya_fitness_sam", 0, [
 ("single", 60000, ("тренажёрный зал", "trenajyor zali")), ("pack", 350000, ("8 посещений", "8 tashrif")),
 ("pack", 500000, ("12 посещений", "12 tashrif")), ("pack", 700000, ("26 посещений", "26 tashrif")),
 ("pack", 600000, ("групповые, 12 занятий", "guruh, 12 mashgʻulot"))], ("Женский клуб.", "Ayollar klubi."))
add(["sharkclub-bukhara", "life-fitness"], "lifefitness_sharqclub", 8, [
 ("single", 50000, M), ("single", 20000, W), ("month", 350000, M), ("month", 250000, W),
 ("6m", 1800000, M), ("year", 2500000, M), ("year", 1800000, W)])
add(["new-life-bukhara"], "fitness_club_newlife_", 39, [
 ("month", 450000, ("тренажёрный зал", "trenajyor zali")), ("3m", 1250000, None), ("6m", 2550000, None),
 ("other", 400000, ("групповой фитнес, месяц", "guruh fitnes, oylik")), ("other", 350000, ("зумба, месяц", "zumba, oylik"))])
add(["infinite-fitness"], "infinitefitness_uz", 1, [
 ("single", 70000, ("стандарт", "standart")), ("month_day", 400000, ("07:00–16:00", "07:00–16:00")),
 ("month", 550000, ("стандарт, через день", "standart, kunora")), ("month", 650000, ("стандарт, каждый день", "standart, har kuni")),
 ("month", 900000, ("премиум, каждый день", "premium, har kuni")), ("3m", 1850000, ("стандарт, каждый день", "standart, har kuni")),
 ("6m", 3400000, ("стандарт, каждый день", "standart, har kuni")), ("year", 6500000, ("стандарт, каждый день", "standart, har kuni")),
 ("trainer", 1200000, None)], ("Студентам скидка 10%.", "Talabalarga 10% chegirma."))
add(["mono-studio"], "mono_studio.nav", 37, [
 ("single", 40000, None), ("pack", 350000, ("12 занятий, одно направление", "12 mashgʻulot, bitta yoʻnalish")),
 ("pack", 600000, ("24 занятия, два направления", "24 mashgʻulot, ikki yoʻnalish")), ("3m", 1000000, ("36 занятий", "36 mashgʻulot"))])
add(["family-cf"], "family_cf_club", 60, [
 ("single", 100000, None), ("month", 700000, ("3 раза в неделю, 60 мин", "haftasiga 3 marta, 60 daq")),
 ("month", 1000000, ("PRO, 90 мин", "PRO, 90 daq")), ("month", 400000, ("open gym", "open gym")), ("other", 500000, ("детский, месяц", "bolalar, oylik"))])
add(["fitcity-jurjoniy"], "fitcity_jurjoniy", 70, [
 ("single", 150000, None), ("month", 800000, M), ("month", 600000, W), ("3m", 2200000, M), ("3m", 1600000, W),
 ("6m", 3800000, M), ("6m", 2800000, W), ("year", 5700000, M), ("year", 4300000, W)])
add(["un-fitness-club"], "unfitnessclub", 10, [
 ("month_day", 550000, ("мужчины, 06:00–16:00", "erkaklar, 06:00–16:00")), ("month", 750000, M),
 ("month_day", 350000, ("женщины, 06:00–16:00", "ayollar, 06:00–16:00")), ("month", 490000, W),
 ("3m", 1800000, M), ("3m", 1250000, W), ("6m", 3100000, M), ("6m", 2000000, W), ("year", 5400000, M), ("year", 3500000, W)],
 hours=DAILY("06:00", "24:00"))
add(["infit"], "infit.uz", 61, [
 ("single", 40000, M), ("single", 30000, W), ("pack", 500000, ("мужчины, 15 посещений", "erkaklar, 15 tashrif")),
 ("month", 750000, M), ("month", 550000, W), ("3m", 2000000, M), ("3m", 1400000, W), ("6m", 3600000, M), ("6m", 2750000, W),
 ("year", 5000000, M), ("year", 4200000, W)])
add(["champs-gym"], "champs_gym_club", 41, [
 ("single", 50000, None), ("pack", 500000, ("мужчины, 12 тренировок", "erkaklar, 12 mashgʻulot")), ("pack", 400000, ("женщины, 12 тренировок", "ayollar, 12 mashgʻulot")),
 ("month", 600000, ("мужчины, VIP", "erkaklar, VIP")), ("month", 500000, ("женщины, VIP", "ayollar, VIP")),
 ("3m", 1500000, M), ("6m", 2400000, M), ("year", 3600000, M), ("year", 2400000, W)])
add(["foryou"], "foryou.women.studio", 45, [
 ("single", 150000, None), ("pack", 900000, ("8 занятий", "8 mashgʻulot")), ("pack", 1300000, ("12 занятий", "12 mashgʻulot")),
 ("pack", 3000000, ("36 занятий", "36 mashgʻulot"))], ("Женская студия.", "Ayollar studiyasi."))
add(["sof-padel"], "sofpadel.uz", 21, [
 ("other", 400000, ("аренда корта, 1 час", "kort ijarasi, 1 soat")), ("other", 300000, ("аренда от 2 часов, за час", "2 soatdan ijara, soatiga")),
 ("other", 280000, ("утро 06:00–12:00, 1 час", "ertalab 06:00–12:00, 1 soat"))])
add(["yunusobod-gallery-padel"], "padelgalleryclub", 21, [
 ("other", 300000, ("корт за час, 08:00–18:00", "kort soatiga, 08:00–18:00")), ("other", 350000, ("корт за час, 18:00–23:00", "kort soatiga, 18:00–23:00"))])
add(["my-fitness"], "mftashkent", 44, [
 ("month_day", 750000, ("мужчины, 12 занятий, 08:00–16:00", "erkaklar, 12 mashgʻulot, 08:00–16:00")),
 ("month", 850000, ("мужчины, 12 занятий", "erkaklar, 12 mashgʻulot")), ("month", 950000, ("мужчины, VIP", "erkaklar, VIP")),
 ("month", 650000, ("женщины, 12 занятий", "ayollar, 12 mashgʻulot")), ("month", 800000, ("женщины, VIP", "ayollar, VIP")),
 ("3m", 2295000, M), ("3m", 1560000, W), ("6m", 4080000, M), ("6m", 2925000, W), ("year", 7140000, M), ("year", 5850000, W)])
add(["crocus-fitness"], "crocus.fit", 36, [
 ("single", 100000, None), ("month", 800000, None), ("3m", 1900000, None), ("6m", 3000000, None), ("year", 5000000, None)])
add(["land-fitness"], "landfitnes.uz", 31, [
 ("single", 100000, M), ("single", 80000, W), ("month", 750000, ("мужчины, безлимит", "erkaklar, cheksiz")),
 ("month", 650000, ("женщины, безлимит", "ayollar, cheksiz")), ("month_day", 650000, ("мужчины, 00:00–15:00", "erkaklar, 00:00–15:00")),
 ("month_day", 550000, ("женщины, 00:00–15:00", "ayollar, 00:00–15:00")), ("3m", 1800000, M), ("3m", 1500000, W),
 ("6m", 2800000, M), ("6m", 2400000, W), ("year", 4200000, M), ("year", 3700000, W), ("trainer", 700000, ("Сергели", "Sergeli")),
 ("trainer", 600000, ("Чиланзар", "Chilonzor"))])
add(["levistudio-uz", "studiya-baleta-i-sovremennogo-tantsa-marii-levitskoy"], "levistudio.uz", 15, [
 ("pack", 650000, ("балет 3+, 8 занятий", "balet 3+, 8 mashgʻulot")), ("pack", 750000, ("балет 4+, 8 занятий", "balet 4+, 8 mashgʻulot")),
 ("pack", 800000, ("балет 4+, 12 занятий", "balet 4+, 12 mashgʻulot")), ("pack", 700000, ("взрослые направления 16+, 8 занятий", "kattalar 16+, 8 mashgʻulot")),
 ("pack", 750000, ("взрослые направления 16+, 12 занятий", "kattalar 16+, 12 mashgʻulot"))], ("Первое пробное занятие бесплатно.", "Birinchi sinov darsi bepul."))
add(["wellness-fitness"], "wellness_fitness_gym", 18, [
 ("single", 100000, M), ("single", 80000, W), ("month_day", 600000, ("мужчины, 12 посещений, 07:00–19:00", "erkaklar, 12 tashrif, 07:00–19:00")),
 ("month", 800000, ("мужчины, VIP", "erkaklar, VIP")), ("month_day", 400000, ("женщины, 12 посещений, 07:00–19:00", "ayollar, 12 tashrif, 07:00–19:00")),
 ("month", 600000, ("женщины, VIP", "ayollar, VIP")), ("3m", 1900000, ("мужчины, VIP", "erkaklar, VIP")), ("6m", 3360000, ("мужчины, VIP", "erkaklar, VIP")),
 ("year", 5760000, ("мужчины, VIP", "erkaklar, VIP")), ("year", 3600000, ("женщины, VIP", "ayollar, VIP")), ("trainer", 400000, M), ("trainer", 350000, W)])
add(["trenajerniy-zal-will-power"], "wpfitness.uz", 66, [
 ("month", 650000, ("мужчины, через день, 06:00–23:00", "erkaklar, kunora, 06:00–23:00")), ("month", 750000, ("мужчины, каждый день", "erkaklar, har kuni")),
 ("month_day", 450000, ("мужчины, через день, 06:00–13:00", "erkaklar, kunora, 06:00–13:00")),
 ("month", 400000, ("женщины, через день", "ayollar, kunora")), ("month", 450000, ("женщины, каждый день", "ayollar, har kuni")),
 ("3m", 1800000, ("мужчины, каждый день", "erkaklar, har kuni")), ("6m", 3150000, ("мужчины, каждый день", "erkaklar, har kuni")),
 ("year", 4500000, ("мужчины, каждый день", "erkaklar, har kuni")), ("year", 2700000, ("женщины, каждый день", "ayollar, har kuni"))])
add(["challenge"], "challenge.uz", 1, [
 ("month", 1450000, ("FULL 07:00–23:00", "FULL 07:00–23:00")), ("month_day", 1000000, ("SLOT 07:00–12:00 или 12:00–17:00", "SLOT 07:00–12:00 yoki 12:00–17:00")),
 ("3m", 3000000, ("FULL, зимняя скидка", "FULL, qishki chegirma")), ("6m", 4800000, ("FULL, зимняя скидка", "FULL, qishki chegirma")),
 ("year", 6600000, ("FULL, зимняя скидка (без скидки 9 600 000)", "FULL, qishki chegirma (chegirmasiz 9 600 000)"))])
add(["sevora-centre"], "sevora_centre_uz", 7, [
 ("trial", 100000, None), ("pack", 800000, ("8 занятий, любое направление", "8 mashgʻulot, istalgan yoʻnalish")), ("pack", 1000000, ("12 занятий", "12 mashgʻulot"))])
add(["women-kids-fit", "onalar-bolalar-markazi"], "womenkids_premium", 33, [
 ("single", 250000, ("тренажёрный зал без тренера", "murabbiysiz trenajyor zali")), ("pack", 900000, ("тренажёрный зал, 12 занятий", "trenajyor zali, 12 mashgʻulot")),
 ("pack", 950000, ("бассейн + зал, 8 занятий", "basseyn + zal, 8 mashgʻulot")), ("pack", 1050000, ("бассейн + зал, 12 занятий", "basseyn + zal, 12 mashgʻulot")),
 ("3m", 2700000, ("MIX: бассейн, зал, группы, 12 занятий в месяц", "MIX: basseyn, zal, guruhlar, oyiga 12")), ("trial", 120000, ("детские направления", "bolalar yoʻnalishlari"))])
add(["greenfit"], "greenfit.uz", 23, [
 ("pack", 500000, ("тренажёрный зал без тренера, 12 занятий", "murabbiysiz zal, 12 mashgʻulot")),
 ("pack", 700000, ("зал с тренером, 12 занятий", "murabbiy bilan zal, 12 mashgʻulot")), ("pack", 450000, ("микс-фитнес / йога / ЛФК, 12 занятий", "miks-fitnes / yoga / LFK, 12 mashgʻulot")),
 ("3m", 1350000, ("зал без тренера, −10%", "murabbiysiz zal, −10%")), ("6m", 2400000, ("зал без тренера, −20%", "murabbiysiz zal, −20%"))], ("Женский клуб.", "Ayollar klubi."))
add(["beruniy-suv-sport-saroyi"], "beruniy_suvhavzasi", 34, [
 ("pack", 600000, ("взрослые, 12 посещений в месяц", "kattalar, oyiga 12 marta")), ("pack", 450000, ("дети 7–17 лет, 12 посещений", "7–17 yosh, 12 marta"))],
 ("Разовых посещений нет.", "Bir martalik kirish yoʻq."))
add(["reforma"], "reforma_uz", 4, [
 ("month", 1500000, ("VIP, ежедневно, все направления", "VIP, har kuni, barcha yoʻnalishlar")), ("3m", 3600000, None), ("6m", 5970000, None), ("year", 9900000, None),
 ("pack", 395000, ("«Субботний», 4 занятия", "«Shanbalik», 4 mashgʻulot"))], ("Женский клуб, только групповые программы.", "Ayollar klubi, faqat guruh dasturlari."))
add(["monaco-pool"], "monaco.aquapark", 13, [
 ("single", 200000, ("будни, от 12 лет", "ish kunlari, 12 yoshdan")), ("single", 250000, ("сб–вс, от 12 лет", "sha–yak, 12 yoshdan")),
 ("single", 150000, ("будни, дети 3–12 лет", "ish kunlari, 3–12 yosh")), ("other", 1000000, ("абонемент взрослый", "kattalar abonementi")),
 ("other", 700000, ("абонемент детский", "bolalar abonementi"))], ("Дети до 3 лет — бесплатно.", "3 yoshgacha — bepul."))
add(["blessed-fitness-stretching-studio"], "blessed_to_be_shaped", 2, [
 ("pack", 1100000, ("12 занятий, 1 месяц", "12 mashgʻulot, 1 oy")), ("pack", 1300000, ("18 занятий, до 2 месяцев", "18 mashgʻulot, 2 oygacha")),
 ("pack", 1600000, ("24 занятия, до 2 месяцев", "24 mashgʻulot, 2 oygacha")), ("pack", 2300000, ("36 занятий, до 3 месяцев", "36 mashgʻulot, 3 oygacha")),
 ("other", 300000, ("персональная тренировка", "shaxsiy mashgʻulot"))])
add(["balance"], "balance.tashkent", 11, [
 ("single", 100000, None), ("trial", 50000, ("взрослые; детям бесплатно", "kattalar; bolalarga bepul")),
 ("month", 550000, ("2 раза в неделю", "haftasiga 2 marta")), ("month", 600000, ("3 раза в неделю", "haftasiga 3 marta")),
 ("pack", 750000, ("12 занятий с заморозкой", "12 mashgʻulot, muzlatish bilan")), ("other", 300000, ("индивидуальное занятие", "individual mashgʻulot"))])
add(["wellme"], "wellme_uz", 19, [
 ("trial", 100000, None), ("single", 180000, None), ("pack", 1050000, ("8 занятий", "8 mashgʻulot")), ("pack", 1200000, ("12 занятий", "12 mashgʻulot")),
 ("month", 1600000, ("безлимит", "cheksiz")), ("3m", 3000000, ("12 занятий в месяц", "oyiga 12")), ("6m", 4900000, None), ("year", 7200000, None)])
add(["alligator"], "alligatorsportzal", 33, [
 ("single", 50000, None), ("pack", 450000, ("12 тренировок, 09:00–23:00", "12 mashgʻulot, 09:00–23:00")), ("pack", 350000, ("8 тренировок", "8 mashgʻulot")),
 ("month", 600000, ("VIP, 12 тренировок", "VIP, 12 mashgʻulot")), ("3m", 1000000, ("VIP", "VIP")), ("6m", 2000000, ("VIP", "VIP")), ("year", 3500000, ("VIP", "VIP")),
 ("pack", 800000, ("12 тренировок с тренером", "murabbiy bilan 12 mashgʻulot"))], hours=DAILY("09:00", "23:00"))
add(["slim-fit"], "slimfit_uz", 101, [
 ("single", 45000, ("до 17:00", "17:00 gacha")), ("single", 50000, ("после 17:00", "17:00 dan keyin")), ("month", 450000, M), ("month", 400000, W),
 ("3m", 1200000, M), ("3m", 1000000, W), ("6m", 2200000, M), ("6m", 1800000, W)], hours=MOSA("09:00", "22:00"))
add(["fight-factory"], "fight__factory", 4, [
 ("single", 150000, ("групповая, взрослые", "guruh, kattalar")), ("pack", 800000, ("групповые, 12 тренировок", "guruh, 12 mashgʻulot")),
 ("pack", 600000, ("детские, 12 тренировок", "bolalar, 12 mashgʻulot")), ("pack", 800000, ("самостоятельные, 12 тренировок", "mustaqil, 12 mashgʻulot")),
 ("pack", 2500000, ("персональные, 12 тренировок", "shaxsiy, 12 mashgʻulot"))])
add(["runlab-darxan", "runlab-urda"], "run_lab_uz", 20, [
 ("single", 150000, None), ("pack", 900000, ("8 занятий, месяц", "8 mashgʻulot, oy")), ("pack", 1100000, ("12 занятий, месяц", "12 mashgʻulot, oy"))],
 ("Стадион оплачивается отдельно.", "Stadion alohida toʻlanadi."))
add(["airfit"], "airfit_uz", 64, [
 ("other", 500000, ("гимнастика, месяц", "gimnastika, oylik")), ("other", 700000, ("арабские танцы, месяц", "arab raqsi, oylik")),
 ("other", 700000, ("аэробика каждый день, месяц", "aerobika har kuni, oylik"))], ("Женский фитнес-зал.", "Ayollar fitnes zali."))
add(["regidance"], "regina.dance_school", 15, [
 ("other", 600000, ("детские группы, месяц (от)", "bolalar guruhi, oylik (dan)")), ("other", 700000, ("танцы / K-pop / гимнастика, месяц", "raqs / K-pop / gimnastika, oylik"))])
add(["love-to-dance-studio"], "love_todancestudio", 5, [
 ("trial", 120000, None), ("single", 170000, None), ("pack", 900000, ("8 занятий", "8 mashgʻulot")), ("pack", 1000000, ("12 занятий", "12 mashgʻulot")),
 ("other", 300000, ("персональное занятие, от", "shaxsiy mashgʻulot, dan"))])
add(["dancegroup-gulnaz"], "dancegroup_uz", 23, [
 ("single", 150000, ("фитнес", "fitnes")), ("pack", 650000, ("фитнес / ЛФК, 8 занятий", "fitnes / LFK, 8 mashgʻulot")), ("pack", 750000, ("фитнес / ЛФК, 12 занятий", "fitnes / LFK, 12 mashgʻulot")),
 ("pack", 800000, ("арабские танцы, 12 занятий", "arab raqsi, 12 mashgʻulot")), ("pack", 400000, ("детские танцы, 8 занятий", "bolalar raqsi, 8 mashgʻulot"))])
add(["energy-fitness"], "energyfitness.uz", 64, [
 ("single", 60000, None), ("pack", 500000, ("12 посещений, месяц", "12 tashrif, oy")), ("month", 700000, ("VIP", "VIP")),
 ("3m", 1300000, ("36 посещений", "36 tashrif")), ("6m", 2500000, ("72 посещения", "72 tashrif")), ("trainer", 500000, ("12 посещений", "12 tashrif"))])
add(["cozy-nest-grinvich"], "cozynest_fit", 31, [
 ("pack", 800000, ("фитнес / йога / стретчинг / пилатес, 8 занятий", "fitnes / yoga / stretching / pilates, 8 mashgʻulot")),
 ("pack", 1000000, ("фитнес / йога / стретчинг / пилатес, 12 занятий", "fitnes / yoga / stretching / pilates, 12 mashgʻulot")),
 ("pack", 650000, ("танцы, 8 занятий", "raqs, 8 mashgʻulot")), ("pack", 800000, ("танцы, 12 занятий", "raqs, 12 mashgʻulot"))],
 ("Фитнес-студия с тренером, стоимость тренера включена.", "Murabbiyli fitnes-studiya, murabbiy narxi kiritilgan."))
add(["troya"], "troya.sport.complex", 45, [
 ("single", 30000, ("мужчины, до 16:00", "erkaklar, 16:00 gacha")), ("single", 40000, ("мужчины, 16:00–22:00", "erkaklar, 16:00–22:00")), ("single", 25000, W),
 ("month_day", 250000, ("12 посещений, 08:00–16:00", "12 tashrif, 08:00–16:00")), ("month", 300000, ("мужчины, 12 посещений, 08:00–22:00", "erkaklar, 12 tashrif, 08:00–22:00")),
 ("month", 450000, ("Silver: бассейн или зал", "Silver: basseyn yoki zal")), ("month", 1000000, ("Elite: тренер, сауна, бассейн", "Elite: murabbiy, sauna, basseyn")),
 ("6m", 1600000, ("мужчины, Standart Active", "erkaklar, Standart Active")), ("year", 3200000, ("мужчины, Standart Active", "erkaklar, Standart Active")),
 ("other", 50000, ("бассейн, 1 час", "basseyn, 1 soat"))], ("Мужской зал 08:00–23:00, женский 08:00–21:00.", "Erkaklar zali 08:00–23:00, ayollar 08:00–21:00."))
add(["everest-fitness-club"], "everest_fitnessclub", 89, [
 ("single", 40000, None), ("month", 300000, None), ("month", 400000, ("VIP", "VIP")), ("trainer", 400000, None)])
add(["body-balance"], "bodybalance.uz", 2, [
 ("trial", 75000, None), ("single", 150000, None), ("pack", 900000, ("8 посещений", "8 tashrif")), ("pack", 1000000, ("12 посещений", "12 tashrif")),
 ("pack", 1200000, ("Mix 12, все направления", "Mix 12, barcha yoʻnalishlar")), ("pack", 2000000, ("Mix 30", "Mix 30")), ("other", 400000, ("персональная тренировка", "shaxsiy mashgʻulot"))],
 ("Женская студия.", "Ayollar studiyasi."))
add(["lady-fit-studio"], "ladyfitstudio.uz", 4, [
 ("trial", 50000, None), ("single", 100000, None), ("pack", 500000, ("8 занятий, месяц", "8 mashgʻulot, oy")), ("pack", 600000, ("12 занятий, месяц", "12 mashgʻulot, oy")),
 ("3m", 1500000, ("36 занятий", "36 mashgʻulot")), ("pack", 2500000, ("72 занятия", "72 mashgʻulot"))], ("Женская фитнес-студия.", "Ayollar fitnes-studiyasi."))
add(["avant-wellness-hotel"], "avant_swimming", 9, [
 ("pack", 600000, ("бассейн, 9 посещений", "basseyn, 9 tashrif")), ("pack", 800000, ("бассейн, 12 посещений", "basseyn, 12 tashrif")),
 ("pack", 700000, ("зал, 12 посещений", "zal, 12 tashrif")), ("month", 1200000, ("зал + бассейн, 12 посещений", "zal + basseyn, 12 tashrif"))])
add(["alpomish-fitness-namangan"], "alpomish_fitness", 73, [
 ("month", 350000, ("12 тренировок", "12 mashgʻulot")), ("month", 450000, ("VIP", "VIP")), ("3m", 950000, None), ("6m", 1700000, None), ("year", 3000000, None)])

gs = json.load(open(P)); done = set(); skipped = []
for g in gs:
    if g["slug"] not in G: continue
    if any(p.get("byClub") for p in (g.get("prices") or [])):
        skipped.append(g["slug"]); continue
    handle, weeks, prices, extra, hours = G[g["slug"]]
    src = f"https://www.instagram.com/{handle}/"
    out = []
    for kind, amount, note in prices:
        r = {"kind": kind, "amount": amount, "source": src, "checked": D}
        if note: r["note"] = L(*note)
        out.append(r)
    g["prices"] = out
    g["priceNote"] = note_for(weeks, extra)
    if hours and not g.get("hours"): g["hours"] = hours
    done.add(g["slug"])
missing = set(G) - done - set(skipped)
print("обновлено", len(done), "| пропущено (есть byClub)", skipped, "| нет в базе", sorted(missing))
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
