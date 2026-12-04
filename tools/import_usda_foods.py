#!/usr/bin/env python3
"""Сборка датасета калорийности продуктов для страниц «калорийность X» на formada.uz.

Источник: USDA FoodData Central, SR Legacy (CC0), JSON-выгрузка 2018-04.
Только стандартная библиотека Python 3.

Запуск:
  python3 -I tools/import_usda_foods.py <путь к FoodData_Central_sr_legacy_food_json_2018-04.json> [папка import]

Что делает:
  1. Берёт список отобранных продуктов из MAP ниже (fdcId → slug, русское и узбекское название, группа, состояние, синонимы).
  2. Достаёт из USDA ккал (208), белки (203), жиры (204), углеводы (205), клетчатку (291), сахара (269) на 100 г.
  3. Переводит типичные порции из USDA foodPortions на русский; если подходящих нет — ставит разумную порцию с "est": true.
  4. Проверяет: дубли slug / name_ru, совпадение ккал с USDA, ккал ≈ 4Б + 9Ж + 4У.
  5. Пишет import/usda-foods-ru-<дата>.json и import/usda-foods-summary.md.

Формат строки MAP:  fdcId | slug | name_ru | name_uz (или -) | state (или -) | синонимы через ; | примечание-аналог (или пусто)
Строка "## Группа" задаёт группу для следующих строк. Порции вручную: словарь MANUAL_PORTIONS.
"""
import json
import os
import re
import sys
from collections import Counter, OrderedDict

DATE = "2026-12-03"
NUTRIENTS = {"208": "kcal", "203": "p", "204": "f", "205": "c", "291": "fiber", "269": "sugar"}

MAP = r"""
## Фрукты
169941|hurma|Хурма|Xurmo|свежий|хурма японская;королёк|
169134|granat|Гранат|Anor|свежий||
174683|vinograd|Виноград|Uzum|свежий|виноград зелёный;виноград красный;кишмиш свежий|
169911|dynya|Дыня|Qovun|свежий|дыня медовая;торпеда|аналог: USDA honeydew (медовая дыня), у узбекских сортов сахара может быть больше
167765|arbuz|Арбуз|Tarvuz|свежий||
168163|ayva|Айва|Behi|свежий||
171697|abrikos|Абрикос|O'rik|свежий|урюк свежий|
173021|inzhir|Инжир|Anjir|свежий|смоква|
169105|mandarin|Мандарин|Mandarin|свежий||
171688|yabloko|Яблоко|Olma|свежий|яблоко с кожурой|
171689|yabloko-bez-kozhury|Яблоко без кожуры|-|свежий|очищенное яблоко|
168203|yabloko-zelenoe|Яблоко зелёное|-|свежий|гренни смит;семеренко|
173944|banan|Банан|Banan|свежий||
169118|grusha|Груша|Nok|свежий||
169928|persik|Персик|Shaftoli|свежий||
169914|nektarin|Нектарин|-|свежий||
169949|sliva|Слива|Olxo'ri|свежий||
171719|chereshnya|Черешня|Gilos|свежий||
173954|vishnya|Вишня|Olcha|свежий||
167762|klubnika|Клубника|Qulupnay|свежий|земляника садовая|
167755|malina|Малина|Malina|свежий||
173946|ezhevika|Ежевика|-|свежий||
171711|golubika|Голубика|-|свежий|черника|аналог: USDA blueberries (голубика), черника близка
173963|chernaya-smorodina|Чёрная смородина|-|свежий|смородина|
173030|kryzhovnik|Крыжовник|-|свежий||
169913|shelkovica|Шелковица|Tut|свежий|тутовник;тут|
171722|klyukva|Клюква|-|свежий||
168151|unabi|Унаби|Chilonjiyda|свежий|зизифус;китайский финик;джида|
169097|apelsin|Апельсин|Apelsin|свежий||
167746|limon|Лимон|Limon|свежий||
168155|laym|Лайм|-|свежий||
173033|greypfrut|Грейпфрут|-|свежий||
167754|pomelo|Помело|-|свежий||
168153|kivi|Киви|Kivi|свежий||
169124|ananas|Ананас|Ananas|свежий||
169910|mango|Манго|Mango|свежий||
171705|avokado|Авокадо|Avokado|свежий||
168176|feyhoa|Фейхоа|-|свежий||
170169|kokos|Кокос (мякоть)|-|свежий|кокосовая мякоть|
## Сухофрукты и орехи
173941|kuraga|Курага|-|сушёный|урюк;сушёный абрикос|
168162|chernosliv|Чернослив|Qora olxo'ri qoqi|сушёный|сушёная слива|
168165|izyum|Изюм|Mayiz|сушёный|изюм тёмный;кишмиш сушёный|
168164|izyum-svetlyy|Изюм светлый|-|сушёный|изюм золотистый;сабза|
171726|finiki|Финики|-|сушёный|сушёные финики|
168191|finiki-medzhul|Финики Меджул|-|сушёный|королевские финики|
174665|inzhir-sushenyy|Инжир сушёный|-|сушёный|сушёный инжир|
171691|yabloki-sushenye|Яблоки сушёные|-|сушёный|сушёные яблоки;сушка яблочная|
169942|hurma-sushenaya|Хурма сушёная|-|сушёный|сушёная хурма|
168152|unabi-sushenyy|Унаби сушёный|-|сушёный|сушёный зизифус;джида сушёная|
171723|klyukva-sushenaya|Клюква сушёная|-|сушёный|вяленая клюква|
170187|gretskiy-oreh|Грецкий орех|Yong'oq|сырой||
170567|mindal|Миндаль|Bodom|сырой||
170158|mindal-zharenyy|Миндаль жареный|-|жареный||
170184|fistashki|Фисташки|-|сырой||
170185|fistashki-zharenye|Фисташки жареные|-|жареный||
170162|keshyu|Кешью|-|сырой||
170581|funduk|Фундук|-|сырой|лесной орех|
172430|arahis|Арахис|Yeryong'oq|сырой|земляной орех|
173806|arahis-zharenyy|Арахис жареный|-|жареный||
174262|arahis-solenyy|Арахис солёный|-|жареный||
170591|kedrovye-orehi|Кедровые орехи|-|сырой|кедровый орех|
170182|pekan|Пекан|-|сырой|орех пекан|
170190|kashtany-zharenye|Каштаны жареные|-|жареный|каштан съедобный|
170170|kokosovaya-struzhka|Кокосовая стружка|-|сушёный||
170585|orehovaya-smes|Ореховое ассорти|-|жареный|смесь орехов|
170562|semechki|Семечки подсолнечника|Kungaboqar urug'i|сырой|семечки;подсолнечник|
170563|semechki-zharenye|Семечки жареные|-|жареный|жареные семечки подсолнечника|
170556|tykvennye-semechki|Тыквенные семечки|Qovoq urug'i|сырой|семена тыквы|
170557|tykvennye-semechki-zharenye|Тыквенные семечки жареные|-|жареный||
170150|kunzhut|Кунжут|Kunjut|сырой|семена кунжута|
169414|semena-lna|Семена льна|-|сырой|льняное семя|
170554|chia|Семена чиа|-|сырой|чиа|
174266|arahisovaya-pasta|Арахисовая паста|-|-|арахисовое масло (паста)|
168604|tahini|Тахини|-|-|кунжутная паста|
## Овощи и зелень
170457|pomidor|Помидор|Pomidor|свежий|томат|
170456|pomidor-zelenyy|Помидор зелёный|-|свежий||
168409|ogurec|Огурец|Bodring|свежий||
168558|ogurcy-solenye|Огурцы солёные|-|солёный|малосольные огурцы;маринованные огурцы|
170026|kartofel|Картофель сырой|Kartoshka|сырой|картошка|
170440|kartofel-varenyy|Картофель варёный|-|варёный|варёная картошка|
170438|kartofel-v-mundire|Картофель в мундире|-|варёный|картошка в мундире|
170093|kartofel-zapechennyy|Картофель запечённый|-|запечённый|печёная картошка|
170493|kartofelnoe-pyure|Картофельное пюре на молоке|-|варёный|пюре картофельное|
170036|kartofel-zharenyy|Картофель жареный|-|жареный|жареная картошка;драники|аналог: USDA hash brown, home-prepared (тёртый картофель, жаренный на масле)
170698|kartofel-fri|Картофель фри|-|жареный|фри;картошка фри|
168482|batat|Батат|-|сырой|сладкий картофель|
170000|luk|Лук репчатый|Piyoz|свежий|лук|
170004|luk-zharenyy|Лук жареный|-|жареный|пассерованный лук|
170005|zelenyy-luk|Зелёный лук|Ko'k piyoz|свежий|лук-перо|
169246|luk-porey|Лук-порей|-|свежий|порей|
170393|morkov|Морковь|Sabzi|свежий|морковка|
170394|morkov-varenaya|Морковь варёная|-|варёный||
169975|kapusta|Капуста белокочанная|Karam|свежий|капуста|
169976|kapusta-varenaya|Капуста варёная|-|варёный|тушёная капуста|
169977|kapusta-krasnaya|Капуста краснокочанная|-|свежий|красная капуста|
169979|kapusta-pekinskaya|Пекинская капуста|-|свежий|китайская капуста|
170392|kimchi|Кимчи|-|квашеный|чимча;корейская капуста|
169279|kvashenaya-kapusta|Квашеная капуста|-|квашеный||
170383|brusselskaya-kapusta|Брюссельская капуста|-|свежий||
169986|cvetnaya-kapusta|Цветная капуста|Gulkaram|свежий||
170397|cvetnaya-kapusta-varenaya|Цветная капуста варёная|-|варёный||
170379|brokkoli|Брокколи|Brokkoli|свежий||
169967|brokkoli-varenaya|Брокколи варёная|-|варёный||
169145|svekla|Свёкла|Lavlagi|свежий|бурак|
169146|svekla-varenaya|Свёкла варёная|-|варёный||
170108|perec-krasnyy|Перец болгарский красный|Bulg'or qalampiri|свежий|сладкий перец;болгарский перец|
170427|perec-zelenyy|Перец болгарский зелёный|-|свежий||
170106|perec-chili|Перец чили|Achchiq qalampir|свежий|острый перец|
169228|baklazhan|Баклажан|Baqlajon|свежий|синенькие|
169291|kabachok|Кабачок|-|свежий|цукини|
168448|tykva|Тыква|Oshqovoq|свежий||
169296|tykva-zapechennaya|Тыква запечённая|-|запечённый|мускатная тыква|аналог: USDA butternut squash, baked
169230|chesnok|Чеснок|Sarimsoq|свежий||
169231|imbir|Имбирь|Zanjabil|свежий|корень имбиря|
169276|redis|Редис|Rediska|свежий||
168451|redka|Редька|Turp|свежий|дайкон;зелёная редька;маргеланская редька|аналог: USDA oriental radish (дайкон)
170465|repa|Репа|Sholg'om|свежий||
168462|shpinat|Шпинат|Ismaloq|свежий||
169249|salat-listovoy|Салат листовой|-|свежий|листья салата|
169248|salat-aysberg|Салат айсберг|-|свежий||
169387|rukola|Руккола|-|свежий|рукола|
172233|ukrop|Укроп|Shivit|свежий||
170416|petrushka|Петрушка|Petrushka|свежий||
169997|kinza|Кинза|Kashnich|свежий|кориандр зелень;киндза|
172232|bazilik|Базилик|Rayhon|свежий|райхон|
173475|myata|Мята|Yalpiz|свежий|мята свежая|
169988|selderey|Сельдерей|Selderey|свежий|стебель сельдерея|
170076|shchavel|Щавель|Otquloq|свежий||
169998|kukuruza|Кукуруза сладкая|Makkajo'xori|свежий|кукуруза|
169999|kukuruza-varenaya|Кукуруза варёная|-|варёный|варёный початок|
170419|zelenyy-goroshek|Зелёный горошек|Ko'k no'xat|свежий|горошек|
169961|strukovaya-fasol|Стручковая фасоль|-|свежий|фасоль стручковая|
168389|sparzha|Спаржа|-|свежий||
169251|shampinony|Шампиньоны|Qo'ziqorin|свежий|грибы|
169253|shampinony-zharenye|Шампиньоны жареные|-|жареный|грибы жареные|
168580|veshenki|Вешенки|-|свежий||
169094|masliny|Маслины|-|консервированный|чёрные оливки|
169096|olivki|Оливки зелёные|-|консервированный|оливки|
168457|morskaya-kapusta|Морская капуста|-|свежий|ламинария;водоросли|
## Крупы и гарниры
168877|ris|Рис белый|Guruch|сырой|рис длиннозёрный|
168878|ris-varenyy|Рис варёный|-|варёный|рис отварной|
168881|ris-kruglozernyy|Рис круглозёрный|-|сырой|рис для плова|аналог: USDA short-grain white rice; узбекских сортов (девзира, лазер) в USDA нет
168882|ris-kruglozernyy-varenyy|Рис круглозёрный варёный|-|варёный||
169707|ris-proparennyy|Рис пропаренный|-|сырой||
169708|ris-proparennyy-varenyy|Рис пропаренный варёный|-|варёный||
169703|ris-buryy|Рис бурый|-|сырой|коричневый рис|
169704|ris-buryy-varenyy|Рис бурый варёный|-|варёный||
170685|grechka|Гречка|Grechka|сырой|гречневая крупа|
170686|grechka-varenaya|Гречка варёная|-|варёный|гречневая каша|
173904|ovsyanye-hlopya|Овсяные хлопья|Suli yormasi|сырой|геркулес;овсянка сухая|
173905|ovsyanka-na-vode|Овсяная каша на воде|-|варёный|овсянка|
169702|psheno|Пшено|Tariq|сырой|пшённая крупа|
168871|pshennaya-kasha|Пшённая каша на воде|-|варёный||
170284|perlovka|Перловка|-|сырой|перловая крупа|
170285|perlovka-varenaya|Перловка варёная|-|варёный|перловая каша|
170283|yachmen|Ячмень|Arpa|сырой|ячневая крупа|
170688|bulgur|Булгур|-|сырой||
170287|bulgur-varenyy|Булгур варёный|-|варёный||
169699|kuskus|Кускус|-|сырой||
169700|kuskus-varenyy|Кускус варёный|-|варёный||
168874|kinoa|Киноа|-|сырой||
168917|kinoa-varenaya|Киноа варёная|-|варёный||
168933|manka|Манная крупа|-|сырой|манка|
171659|mannaya-kasha|Манная каша на воде|-|варёный||
171654|kukuruznaya-krupa|Кукурузная крупа|-|сырой|мамалыга сухая|
171655|kukuruznaya-kasha|Кукурузная каша на воде|-|варёный|мамалыга|
168889|pshenica|Пшеница|Bug'doy|сырой|зерно пшеницы|
169736|makarony|Макароны|Makaron|сырой|паста;спагетти|
169737|makarony-varenye|Макароны варёные|-|варёный|паста варёная|
169738|makarony-celnozernovye|Макароны цельнозерновые|-|сырой||
169731|yaichnaya-lapsha|Лапша яичная|-|сырой|лапша|
169732|yaichnaya-lapsha-varenaya|Лапша яичная варёная|-|варёный|лапша отварная|
168902|lapsha-domashnyaya|Лапша домашняя варёная|-|варёный|лагманная лапша|аналог: USDA homemade pasta without egg, cooked
168906|soba|Лапша гречневая (соба)|-|сырой|соба|
174258|funchoza|Фунчоза|-|сырой|стеклянная лапша|
168894|muka-pshenichnaya|Мука пшеничная|Un|сырой|мука высший сорт|
168893|muka-celnozernovaya|Мука цельнозерновая|-|сырой||
168886|muka-rzhanaya|Мука ржаная|-|сырой||
170687|muka-grechnevaya|Мука гречневая|-|сырой||
## Бобовые
174256|mash|Маш|Mosh|сырой|бобы мунг|
174257|mash-varenyy|Маш варёный|-|варёный||
169957|prorostki-masha|Ростки маша|-|свежий|проростки сои|
173756|nut|Нут|No'xat|сырой|турецкий горох|
173757|nut-varenyy|Нут варёный|-|варёный||
175193|fasol-krasnaya|Фасоль красная|Loviya|сырой|фасоль|
175194|fasol-krasnaya-varenaya|Фасоль красная варёная|-|варёный||
175202|fasol-belaya|Фасоль белая|-|сырой||
175203|fasol-belaya-varenaya|Фасоль белая варёная|-|варёный||
173735|fasol-chernaya-varenaya|Фасоль чёрная варёная|-|варёный||
172420|chechevica|Чечевица|Yasmiq|сырой|чечевица зелёная;коричневая|
172421|chechevica-varenaya|Чечевица варёная|-|варёный||
174284|chechevica-krasnaya|Чечевица красная|-|сырой||
172428|goroh|Горох колотый|-|сырой|горох сухой|
172429|goroh-varenyy|Горох варёный|-|варёный|гороховая каша|
174270|soya|Соя|Soya|сырой|соевые бобы|
174271|soya-varenaya|Соя варёная|-|варёный||
169282|edamame|Эдамаме|-|свежий|зелёная соя|
172476|tofu|Тофу|-|-|соевый сыр|
172454|humus|Хумус|-|-|хумус домашний|
## Молочные продукты
171265|moloko-3-2|Молоко 3,2%|Sut|-|молоко цельное;молоко|
171267|moloko-2|Молоко 2%|-|-|молоко 2,5%|
170872|moloko-1|Молоко 1%|-|-|молоко 1,5%|
171269|moloko-obezzhirennoe|Молоко обезжиренное|-|-|молоко 0%|
171278|kozye-moloko|Козье молоко|Echki suti|-||
171275|sgushchenka|Сгущёнка|-|-|сгущённое молоко с сахаром;сгущенка|
170876|suhoe-moloko|Сухое молоко|-|-|молоко сухое цельное|
172225|kefir|Кефир 3,2%|Kefir|-|кефир|аналог: USDA cultured buttermilk, whole (≈ кефир 3,2%)
170904|kefir-1|Кефир 1%|-|-|кефир нежирный|
170874|ayran|Айран|Ayron|-|тан|аналог: USDA cultured buttermilk, lowfat
171284|yogurt|Йогурт натуральный|Yogurt|-|йогурт без добавок|
171284|katyk|Катык|Qatiq|-|катык домашний|аналог: USDA plain whole milk yogurt (катык ≈ натуральный йогурт)
170886|yogurt-nizkozhirnyy|Йогурт нежирный|-|-|йогурт 1,5%|
170887|yogurt-obezzhirennyy|Йогурт обезжиренный|-|-|йогурт 0%|
171304|grecheskiy-yogurt|Греческий йогурт|-|-|греческий йогурт цельный|
170894|grecheskiy-yogurt-obezzhirennyy|Греческий йогурт 0%|-|-||
170889|yogurt-fruktovyy|Йогурт фруктовый|-|-|йогурт с наполнителем|
172179|tvorog|Творог 4%|Tvorog|-|творог;зернёный творог|аналог: USDA cottage cheese, creamed (зернёный творог)
172182|tvorog-2|Творог 2%|-|-||аналог: USDA cottage cheese 2%
173417|tvorog-1|Творог 1%|-|-||аналог: USDA cottage cheese 1%
172181|tvorog-obezzhirennyy|Творог обезжиренный|-|-|творог 0%|аналог: USDA cottage cheese nonfat
170851|rikotta|Рикотта|-|-||
173414|syr-chedder|Сыр чеддер|-|-||
171241|syr-gauda|Сыр гауда|-|-||
173419|syr-edam|Сыр эдам|-|-|голландский сыр|
171251|syr-shveycarskiy|Сыр швейцарский|-|-|эмменталь|
173420|syr-feta|Сыр фета|-|-|брынза|аналог: USDA feta (брынза близка)
170845|syr-mocarella|Сыр моцарелла|-|-||
170848|syr-parmezan|Сыр пармезан|-|-||
172177|syr-bri|Сыр бри|-|-||
172175|syr-s-goluboy-plesenyu|Сыр с голубой плесенью|-|-|дор блю;рокфор|
173418|slivochnyy-syr|Сливочный сыр|-|-|крем-чиз;творожный сыр|
170853|plavlenyy-syr|Плавленый сыр|-|-|сыр плавленый|аналог: USDA pasteurized process American cheese
171257|smetana|Сметана 20%|Smetana|-|сметана|
171256|smetana-15|Сметана 15%|-|-|сметана 10%|аналог: USDA sour cream, reduced fat
170859|slivki-33|Сливки 33%|-|-|сливки жирные;сливки для взбивания|
170857|slivki-20|Сливки 20%|-|-||
171255|slivki-10|Сливки 10%|-|-|сливки для кофе|
173177|syvorotochnyy-protein|Сывороточный протеин (изолят)|-|-|протеин;whey|
## Мясо и птица
171077|kurinaya-grudka|Куриная грудка|Tovuq ko'kragi|сырой|куриное филе|
171478|kurinaya-grudka-varenaya|Куриная грудка варёная|-|варёный|филе варёное|
171534|kurinaya-grudka-gril|Куриная грудка на гриле|-|гриль|филе гриль|
171477|kurinaya-grudka-zapechennaya|Куриная грудка запечённая|-|запечённый||
171078|kurinaya-grudka-zharenaya|Куриная грудка жареная|-|жареный||
173614|kurinaya-golen|Куриная голень без кожи|-|сырой|голень|
172373|kurinaya-golen-s-kozhey|Куриная голень с кожей|-|сырой|голяшка|
173612|kurinaya-golen-zapechennaya|Куриная голень запечённая|-|запечённый||
173627|kurinoe-bedro|Куриное бедро без кожи|-|сырой|бедрышко|
172385|kurinoe-bedro-s-kozhey|Куриное бедро с кожей|-|сырой||
173625|kurinoe-bedro-zapechennoe|Куриное бедро запечённое|-|запечённый||
172390|kurinye-krylya|Куриные крылья|-|сырой|крылышки|
173630|kurinye-krylya-zapechennye|Куриные крылья запечённые|-|запечённый||
172378|kurinyy-okorochok|Куриный окорочок|-|сырой|окорочка|
171447|kurica|Курица|Tovuq go'shti|сырой|курица с кожей|
171052|kurica-bez-kozhi|Курица без кожи|-|сырой|мясо курицы|
171450|kurica-zapechennaya|Курица запечённая|-|запечённый|курица гриль|
171051|kurica-varenaya|Курица варёная|-|варёный||
171116|kurinyy-farsh|Куриный фарш|-|сырой||
171060|kurinaya-pechen|Куриная печень|Tovuq jigari|сырой||
174491|kurinaya-pechen-zharenaya|Куриная печень жареная|-|жареный||
171458|kurinye-serdechki|Куриные сердечки|-|сырой||
171456|kurinye-zheludki|Куриные желудки|-|сырой|пупки|
171098|indeyka-grudka|Грудка индейки|-|сырой|филе индейки|
171496|indeyka-grudka-zapechennaya|Грудка индейки запечённая|-|запечённый||
171480|indeyka|Индейка|Kurka go'shti|сырой|мясо индейки|
171481|indeyka-zapechennaya|Индейка запечённая|-|запечённый||
171505|farsh-indeyki|Фарш индейки|-|сырой||
172410|utka|Утка|O'rdak go'shti|сырой|утятина|
172409|utka-zapechennaya|Утка запечённая|-|запечённый||
172418|perepelka|Перепёлка|Bedana|сырой|перепел|
172521|krolik|Кролик|-|сырой|крольчатина|
174760|govyadina|Говядина постная|Mol go'shti|сырой|говядина|
174757|govyadina-s-zhirom|Говядина с жиром|-|сырой||
170208|govyadina-prigotovlennaya|Говядина варёная|-|варёный|отварная говядина|аналог: USDA composite of retail cuts, cooked (разные способы приготовления)
171767|govyazhya-vyrezka|Говяжья вырезка|-|сырой|вырезка;тендерлойн|
170641|steyk-iz-vyrezki|Стейк из говяжьей вырезки|-|гриль|филе-миньон|
171206|govyadina-lopatka|Говяжья лопатка|-|сырой|говядина для тушения|
171203|govyadina-tushenaya|Говядина тушёная|-|тушёный||
171757|govyadina-okorok|Говяжий окорок|-|сырой|кострец;огузок|
168607|govyazhya-grudinka|Говяжья грудинка|-|сырой|брискет|
172169|govyazhi-rebra|Говяжьи рёбра|-|сырой||
174036|govyazhiy-farsh|Говяжий фарш|-|сырой|фарш 20% жира|
171796|govyazhiy-farsh-15|Говяжий фарш 15%|-|сырой||
171790|govyazhiy-farsh-postnyy|Говяжий фарш постный 5%|-|сырой||
171799|govyazhiy-farsh-zharenyy|Говяжий фарш жареный|-|жареный||
169451|govyazhya-pechen|Говяжья печень|Mol jigari|сырой|печень|
168627|govyazhya-pechen-zharenaya|Говяжья печень жареная|-|жареный||
170196|govyaziy-yazyk|Говяжий язык|-|сырой|язык|
170598|govyaziy-yazyk-varenyy|Говяжий язык варёный|-|варёный||
168625|govyazhe-serdce|Говяжье сердце|-|сырой||
170599|rubec|Рубец|-|сырой|требуха|
173817|telyatina|Телятина|Buzoq go'shti|сырой||
174307|baranina|Баранина постная|Qo'y go'shti|сырой|баранина|
172479|baranina-s-zhirom|Баранина с жиром|-|сырой|жирная баранина|
172480|baranina-prigotovlennaya|Баранина варёная|-|варёный|отварная баранина|аналог: USDA lamb composite, cooked (разные способы)
174313|baranya-noga|Баранья нога|-|сырой|баранья ляжка|
174314|baranya-noga-zapechennaya|Баранья нога запечённая|-|запечённый||
174326|baranya-lopatka|Баранья лопатка|-|сырой||
174321|baranyi-rebryshki|Бараньи рёбрышки|-|сырой|корейка баранья|
174322|baranyi-rebryshki-zharenye|Бараньи рёбрышки жареные|-|гриль|рёбрышки на мангале|
174370|baraniy-farsh|Бараний фарш|-|сырой||
172531|baranya-pechen|Баранья печень|Qo'y jigari|сырой||
172533|baranya-pechen-zharenaya|Баранья печень жареная|-|жареный||
175303|kozlyatina|Козлятина|Echki go'shti|сырой|мясо козы|
175086|konina|Конина|Ot go'shti|сырой|мясо лошади|
175087|konina-zapechennaya|Конина запечённая|-|запечённый||
168220|svinina|Свинина постная|-|сырой|свинина|
168249|svinaya-vyrezka|Свиная вырезка|-|сырой||
167902|svinoy-farsh|Свиной фарш|-|сырой||
170606|kolbasa-kopchenaya|Колбаса говяжья копчёная|-|копчёный|копчёная колбаса|аналог: USDA beef sausage, cured, smoked
171633|sosiski|Сосиски|-|варёный|сардельки|аналог: USDA frankfurter, meat and poultry
170604|vyalenaya-govyadina|Вяленая говядина|-|вяленый|бастурма|аналог: USDA beef, cured, dried
## Рыба и морепродукты
173686|losos|Лосось|Losos|сырой|лосось дикий|
175167|semga|Сёмга|-|сырой|лосось атлантический;сёмга охлаждённая|
175168|semga-zapechennaya|Сёмга запечённая|-|запечённый|лосось запечённый|
171985|losos-kopchenyy|Лосось холодного копчения|-|копчёный|слабосолёный лосось|
175138|gorbusha|Горбуша|-|сырой||
173689|keta|Кета|-|сырой||
173724|gorbusha-konservy|Горбуша консервированная|-|консервированный|консервы горбуша|
173717|forel|Форель|Gulmohi|сырой|форель радужная|
173718|forel-zapechennaya|Форель запечённая|-|запечённый||
171952|karp|Карп|-|сырой|сазан|
173680|shchuka|Щука|-|сырой||
173678|okun|Окунь|-|сырой|окунь речной|
174186|som|Сом|Laqqa|сырой||
171955|treska|Треска|-|сырой||
171956|treska-zapechennaya|Треска запечённая|-|запечённый||
173725|mintay|Минтай|-|сырой||
173726|mintay-varenyy|Минтай варёный|-|варёный||
175176|tilapiya|Тилапия|-|сырой||
173701|osetr|Осётр|-|сырой||
174200|paltus|Палтус|-|сырой||
175116|seld|Сельдь|Seld|сырой|селёдка|
175118|seld-marinovannaya|Сельдь маринованная|-|маринованный|селёдка в маринаде|
175119|skumbriya|Скумбрия|-|сырой|макрель|
168149|skumbriya-solenaya|Скумбрия солёная|-|солёный||
175142|sibas|Сибас|-|сырой|морской окунь|
175156|tunec|Тунец|-|сырой||
173709|tunec-v-sobstvennom-soku|Тунец консервированный в собственном соку|-|консервированный|тунец в воде|
173708|tunec-v-masle|Тунец консервированный в масле|-|консервированный||
175139|sardiny-v-masle|Сардины в масле|-|консервированный|шпроты|
175140|sardiny-v-tomate|Сардины в томате|-|консервированный||
174188|ikra|Икра красная и чёрная|-|-|красная икра;чёрная икра|
174210|krevetki|Креветки|-|сырой||
171971|krevetki-varenye|Креветки варёные|-|варёный||
174223|kalmar|Кальмар|-|сырой||
174216|midii|Мидии|-|сырой||
174218|osminog|Осьминог|-|сырой||
174202|krab|Краб варёный|-|варёный|камчатский краб|
174203|krabovye-palochki|Крабовые палочки|-|-|сурими|
## Яйца
171287|yayco|Яйцо куриное|Tuxum|сырой|яйцо;куриное яйцо|
173424|yayco-varenoe|Яйцо варёное|-|варёный|яйцо вкрутую|
173423|yaichnica|Яичница|-|жареный|жареное яйцо;глазунья|
172185|omlet|Омлет|-|жареный||
172187|yayco-boltunya|Яйцо-болтунья|-|жареный|скрэмбл|
172186|yayco-pashot|Яйцо пашот|-|варёный||
172183|yaichnyy-belok|Яичный белок|-|сырой|белок яйца|
172184|yaichnyy-zheltok|Яичный желток|-|сырой|желток|
172191|perepelinoe-yayco|Перепелиное яйцо|Bedana tuxumi|сырой|перепелиные яйца|
172189|utinoe-yayco|Утиное яйцо|-|сырой||
## Хлеб и выпечка
171845|lepeshka|Лепёшка тандырная|Non|-|узбекская лепёшка;нон;патыр|аналог: USDA naan (тандырный хлеб); узбекской лепёшки в USDA нет
174924|hleb-belyy|Хлеб белый|-|-|хлеб пшеничный|
174925|tost|Тост|-|поджаренный|поджаренный хлеб|
172684|hleb-rzhanoy|Хлеб ржаной|-|-|чёрный хлеб|
172688|hleb-celnozernovoy|Хлеб цельнозерновой|-|-||
168013|hleb-mnogozernovoy|Хлеб многозерновой|-|-|зерновой хлеб|
172675|baton|Батон|-|-|багет;французский хлеб|
172816|pita|Пита|-|-|питта|
173242|lavash|Лаваш|-|-|тортилья пшеничная|аналог: USDA flour tortilla
171844|chapati|Чапати|-|-|роти|
172793|bulochka|Булочка|-|-|булка|
174987|kruassan|Круассан|-|-||
175034|bulochka-s-koricey|Булочка с корицей|-|-|синнабон|
172758|ponchik|Пончик|-|-|пончик глазированный|
175009|oladi|Оладьи|-|жареный|панкейки|
175039|vafli|Вафли|-|-|вафли домашние|
172706|biskvit|Бисквит|-|-||
174940|keks|Кекс|-|-|фунтовый кекс|
172711|chizkeyk|Чизкейк|-|-||
174934|tort-shokoladnyy|Торт шоколадный|-|-||
174945|tort-biskvitnyy|Торт бисквитный с кремом|-|-|торт|
175011|yablochnyy-pirog|Яблочный пирог|-|-|шарлотка|аналог: USDA apple pie, commercially prepared
172765|maffin|Маффин|-|-|кекс с черникой|
172791|testo-filo|Тесто фило|-|-||
172819|pesochnoe-pechene|Печенье песочное|-|-|печенье сливочное|
172725|ovsyanoe-pechene|Печенье овсяное|-|-||
172716|pechene-s-shokoladom|Печенье с шоколадной крошкой|-|-||
171867|pechene-mariya|Печенье Мария|-|-|галетное печенье|
172746|kreker|Крекер|-|-|крекеры солёные|
172751|suhari|Сухари|-|-|гренки|
172806|panirovochnye-suhari|Панировочные сухари|-|-||
## Масла и жиры
171025|podsolnechnoe-maslo|Масло подсолнечное|Kungaboqar yog'i|-|растительное масло|
171024|hlopkovoe-maslo|Масло хлопковое|Paxta yog'i|-|хлопковое масло|
171413|olivkovoe-maslo|Масло оливковое|Zaytun yog'i|-||
171029|kukuruznoe-maslo|Масло кукурузное|-|-||
172336|rapsovoe-maslo|Масло рапсовое|-|-|канола|
171016|kunzhutnoe-maslo|Масло кунжутное|Kunjut yog'i|-||
167702|lnyanoe-maslo|Масло льняное|Zig'ir yog'i|-||
171412|kokosovoe-maslo|Масло кокосовое|-|-||
173430|slivochnoe-maslo|Масло сливочное|Sariyog'|-|сливочное масло 82%|
171314|toplenoe-maslo|Масло топлёное|-|-|гхи|
171401|salo|Смалец|-|-|свиной жир;лярд|
171400|govyazhiy-zhir|Говяжий жир|-|-|топлёный говяжий жир|
174309|kurdyuk|Курдючное сало|Dumba|-|бараний жир;курдюк|аналог: USDA lamb separable fat, raw (жир с бараньих отрубов, не чистый курдюк)
173564|kurinyy-zhir|Куриный жир|-|-||
172346|margarin|Маргарин|-|-||
171009|mayonez|Майонез|-|-||
## Сладости
169655|sahar|Сахар|Shakar|-|сахар-песок|
168833|korichnevyy-sahar|Сахар коричневый|-|-|тростниковый сахар|
169656|saharnaya-pudra|Сахарная пудра|-|-||
169640|med|Мёд|Asal|-||
169641|varene|Варенье|Murabbo|-|джем;конфитюр|
167587|molochnyy-shokolad|Шоколад молочный|-|-|молочный шоколад|
170271|temnyy-shokolad|Шоколад тёмный 45–59%|-|-|тёмный шоколад|
170272|gorkiy-shokolad-60|Шоколад горький 60–69%|-|-||
170273|gorkiy-shokolad-70|Шоколад горький 70–85%|-|-|горький шоколад|
167571|belyy-shokolad|Шоколад белый|-|-|белый шоколад|
167996|halva|Халва|Holva|-|халва кунжутная;тахинная халва|аналог: USDA halavah (кунжутная); подсолнечной халвы в USDA нет
167995|zefir|Зефир|-|-|маршмеллоу|аналог: USDA marshmallows
167989|marmelad|Мармелад|-|-|желейные конфеты|аналог: USDA gumdrops
167974|iriski|Ириски|-|-|карамель сливочная|
167990|ledency|Леденцы|-|-|карамель леденцовая|
169060|nuga|Нуга|-|-|нуга с орехами|
169586|kozinak|Козинак|-|-|арахисовый козинак|аналог: USDA peanut brittle
169580|trufeli|Конфеты трюфели|-|-|трюфели|
167978|konfety-shokoladnye|Конфеты шоколадные с помадкой|-|-|шоколадные конфеты|аналог: USDA sweet chocolate coated fondant
168001|arahis-v-shokolade|Арахис в шоколаде|-|-||
168000|shokoladnaya-pasta|Шоколадно-ореховая паста|-|-|нутелла|
169593|kakao-poroshok|Какао-порошок|-|-|какао|
167575|morozhenoe|Мороженое сливочное|Muzqaymoq|-|мороженое;мороженое ванильное|
167573|plombir|Мороженое пломбир|-|-|пломбир|аналог: USDA ice cream, vanilla, rich
168809|morozhenoe-shokoladnoe|Мороженое шоколадное|-|-||
172736|vafli-s-nachinkoy|Вафли с кремовой начинкой|-|-|вафли сладкие|
## Напитки
173647|voda|Вода|Suv|-|питьевая вода|
174842|mineralnaya-voda|Газированная вода|-|-|минералка;содовая|
173227|chay-chernyy|Чай чёрный|Qora choy|-|чай без сахара|
171917|chay-zelenyy|Чай зелёный|Ko'k choy|-|кок-чай|
173232|chay-travyanoy|Чай травяной|-|-|травяной чай|
171946|karkade|Каркаде|-|-|чай из гибискуса|
171890|kofe|Кофе чёрный|Qahva|-|кофе заварной;американо|
171891|espresso|Эспрессо|-|-||
174130|kofe-rastvorimyy|Кофе растворимый (напиток)|-|-|растворимый кофе|
171893|kofe-rastvorimyy-poroshok|Кофе растворимый (порошок)|-|-||
171277|kakao-na-moloke|Какао на молоке|-|-|горячий шоколад|
170879|shokoladnoe-moloko|Шоколадное молоко|-|-|молочный коктейль шоколадный|
169098|apelsinovyy-sok-svezhiy|Апельсиновый сок свежевыжатый|-|-|фреш апельсиновый|
169100|apelsinovyy-sok|Апельсиновый сок|-|-|сок апельсиновый в пакете|
173933|yablochnyy-sok|Яблочный сок|Olma sharbati|-||
173042|vinogradnyy-sok|Виноградный сок|-|-||
167787|granatovyy-sok|Гранатовый сок|Anor sharbati|-||
170545|tomatnyy-sok|Томатный сок|-|-||
171704|abrikosovyy-nektar|Абрикосовый нектар|-|-|абрикосовый сок|
168185|persikovyy-nektar|Персиковый нектар|-|-|персиковый сок|
167747|limonnyy-sok|Лимонный сок|-|-||
170491|morkovnyy-sok|Морковный сок|-|-||
171903|klyukvennyy-mors|Клюквенный морс|-|-|морс|аналог: USDA cranberry juice cocktail
174852|kola|Кола|-|-|кока-кола;пепси|
171876|kola-zero|Кола зеро|-|-|кола без сахара;диетическая кола|аналог: USDA low calorie cola with saccharin
173205|limonad|Лимонад|-|-|спрайт;газировка лимон-лайм|
174854|apelsinovaya-gazirovka|Апельсиновая газировка|-|-|фанта|
174108|energetik|Энергетик|-|-|энергетический напиток|
168746|pivo|Пиво|Pivo|-|пиво светлое|
168749|pivo-lajt|Пиво лайт|-|-|лёгкое пиво|
173190|vino-krasnoe|Вино красное сухое|-|-|красное вино|
173201|vino-beloe|Вино белое сухое|-|-|белое вино|аналог: USDA Sauvignon Blanc
171908|vino-roze|Вино розовое|-|-|розе|
173176|vino-desertnoe|Вино десертное|-|-|сладкое вино;крепленое вино|
174818|vodka|Водка|Aroq|-||
174815|konyak|Коньяк|-|-|бренди|аналог: USDA distilled spirits 80 proof (40%)
174819|viski|Виски|-|-||
## Снеки
169677|chipsy|Чипсы картофельные|-|жареный|чипсы|
167537|kukuruznye-chipsy|Кукурузные снеки|-|-|кукурузные палочки|
167558|nachos|Начос|-|-|кукурузные чипсы;тортилья-чипсы|
167959|popkorn|Попкорн без масла|-|-|попкорн|
167549|popkorn-s-maslom|Попкорн с маслом|-|-|попкорн для микроволновки|
167555|krendeli|Крендельки солёные|-|-|претцели|
167542|batonchik-myusli|Батончик мюсли|-|-|гранола-батончик|
171646|granola|Гранола|-|запечённый|мюсли запечённые|
167561|orehovaya-smes-s-suhofruktami|Смесь орехов и сухофруктов|-|-|трейл-микс|
168849|bananovye-chipsy|Банановые чипсы|-|-||
167536|dzherki|Джерки|-|вяленый|вяленое мясо;мясные чипсы|
167557|hlebcy-risovye|Хлебцы рисовые|-|-|рисовые хлебцы|
172752|suhariki|Сухарики со вкусом|-|-|кириешки;хрустящие гренки|аналог: USDA croutons, seasoned
"""

# Порции вручную (когда USDA не даёт удобной): fdcId -> [(ru, g)], помечаются est
MANUAL_PORTIONS = {
    "171845": [("1 лепёшка", 250), ("четверть лепёшки", 60)],
    "167765": [("1 ломоть", 280), ("1 стакан кубиками", 152)],
    "169911": [("1 ломоть", 160)],
    "174309": [("1 кусочек", 10)],
    "171077": [("1 грудка (половинка)", 170)],
    "173941": [("1 шт.", 7), ("горсть", 30)],
    "168162": [("1 шт.", 9.5), ("горсть", 30)],
    "167996": [("1 кусочек", 30)],
    "174188": [("1 ч. ложка", 8), ("1 ст. ложка", 16)],
    # третий элемент False — вес взят из USDA foodPortions, просто подписан вручную
    "172675": [("1 ломтик", 30)],
    "174987": [("1 шт., средний", 57, False), ("1 шт., мелкий", 42, False)],
    "174202": [("1 фаланга", 134, False)],
    "171304": [("1 стаканчик", 170), ("1 ст. ложка", 15)],
    "170894": [("1 стаканчик", 170, False), ("1 ст. ложка", 15)],
    "170903": [("1 стаканчик", 170, False), ("1 ст. ложка", 15)],
    "170889": [("1 стаканчик", 170, False), ("1 стакан (240 мл)", 245, False)],
    "171241": [("1 ломтик", 20), ("порция", 30)],
    "173419": [("1 ломтик", 20), ("порция", 30)],
    "170848": [("1 ст. ложка тёртого", 5), ("кусочек", 10.3, False)],
    "173414": [("1 ломтик", 20), ("порция", 30)],
    "171844": [("1 лепёшка", 68, False)],
    "168163": [("1 шт. (съедобная часть)", 92, False)],
    "168151": [("1 шт.", 15), ("горсть", 50)],
    "173177": [("1 мерная ложка", 30)],
}

LIQUID_DAIRY = {"171265", "171267", "170872", "171269", "171278", "172225", "170904", "170874",
                "171284", "170886", "170887", "170859", "170857", "171255"}
SPIRITS = {"174818", "174815", "174819", "174817"}
WINES = {"173190", "173201", "171908", "173176"}
BEERS = {"168746", "168749", "171906"}
SODAS = {"174852", "171876", "173205", "174854", "171869", "174108", "174842", "173647"}

GROUP_DEFAULTS = {
    "Фрукты": [("порция", 150)],
    "Сухофрукты и орехи": [("горсть", 30)],
    "Овощи и зелень": [("порция", 100)],
    "Крупы и гарниры": [("порция", 150)],
    "Бобовые": [("порция", 150)],
    "Молочные продукты": [("порция", 100)],
    "Мясо и птица": [("порция", 150)],
    "Рыба и морепродукты": [("порция", 150)],
    "Яйца": [("1 шт.", 50)],
    "Хлеб и выпечка": [("1 кусок", 50)],
    "Масла и жиры": [("1 ст. ложка", 14)],
    "Сладости": [("порция", 30)],
    "Напитки": [("стакан 250 мл", 250)],
    "Снеки": [("пачка", 30)],
}
RAW_GRAIN_DEFAULT = [("порция сухой крупы", 70)]


def amt_str(a):
    if a is None or a == 1:
        return "1"
    fr = {0.5: "½", 0.25: "¼", 0.33: "⅓", 0.333: "⅓", 0.75: "¾", 1.5: "1½"}
    if a in fr:
        return fr[a]
    return ("%g" % a).replace(".", ",")


SIZE = [("extra large", "очень крупный"), ("jumbo", "очень крупный"), ("extra small", "очень мелкий"),
        ("large", "крупный"), ("medium", "средний"), ("small", "мелкий")]
NOUNS = [
    (r"^breast", "грудка"), (r"^drumstick", "голень"), (r"^thigh", "бедро"), (r"^wing", "крыло"),
    (r"^leg", "окорочок"), (r"^fillet", "филе"), (r"^steak", "стейк"), (r"^chop", "отбивная"),
    (r"^clove", "зубчик"), (r"^sprig", "веточка"), (r"^stalk", "стебель"), (r"^head", "кочан"),
    (r"^spear", "побег"), (r"^ear", "початок"), (r"^leaf|^leaves", "лист"), (r"^date", "финик"),
    (r"^fig", "плод"), (r"^prune", "шт."), (r"^fruit", "шт."), (r"^item|^each|^whole", "шт."),
    (r"^slice", "ломтик"), (r"^piece(?!, cooked)", "кусочек"), (r"^nut|^kernel", "ядро"),
    (r"^cookie", "печенье"), (r"^bar\b", "плитка"), (r"^pat\b", "кусочек"), (r"^egg", "яйцо"),
    (r"^roll", "булочка"), (r"^muffin", "маффин"), (r"^doughnut", "пончик"), (r"^croissant", "круассан"),
    (r"^pancake", "оладья"), (r"^waffle", "вафля"), (r"^pita|^pocket", "пита"), (r"^tortilla", "лепёшка"),
    (r"^naan", "лепёшка"), (r"^cake\b", "шт."), (r"^piece, cooked", "кусок"), (r"^serving", "порция"),
    (r"^bun", "булочка"), (r"^pie\b", "пирог целиком"), (r"^shrimp", "креветка"), (r"^oyster|^mussel", "шт."),
    (r"^stick", "палочка"), (r"^candy|^piece\b", "конфета"), (r"^pepper", "шт."), (r"^tomato", "шт."),
    (r"^radish", "шт."), (r"^carrot", "шт."), (r"^cucumber", "шт."), (r"^potato", "шт."), (r"^onion", "шт."),
    (r"^apple|^pear|^peach|^plum|^apricot|^kiwi|^lemon|^orange|^tangerine|^mango|^avocado|^banana", "шт."),
    (r"^cherry|^cherries|^berry|^grape", "шт."), (r"^olive", "шт."), (r"^cracker", "шт."), (r"^cubic inch", None),
]
SKIP = re.compile(r"\boz\b|\blb\b|package|container|jar|quart|pint|gallon|yield|unit|roast|refuse|crust not|"
                  r"drink, |can\b|bottle|ns as to|nlea|cubic|scoop|envelope|packet|tub|batch|recipe", re.I)


def translate_portion(mod, amount, g):
    if not mod or not g:
        return None
    m = mod.strip().lower()
    if SKIP.search(m):
        return None
    a = amt_str(amount)
    if m.startswith("cup"):
        suf = ""
        if re.search(r"chopped|diced|cubes|pieces|cut", m):
            suf = ", нарезанный"
        elif re.search(r"slice", m):
            suf = ", ломтиками"
        elif re.search(r"shredded|grated", m):
            suf = ", тёртый"
        elif "mashed" in m or "pureed" in m:
            suf = ", пюре"
        elif "halves" in m:
            suf = ", половинки"
        elif "whole" in m:
            suf = ", целые"
        word = "стакан" if a == "1" else "стакана"
        return (f"{a} {word} (240 мл){suf}", g)
    if re.match(r"tbsp|tablespoon", m):
        return (f"{a} ст. ложка" if a == "1" else f"{a} ст. ложки", g)
    if re.match(r"tsp|teaspoon", m):
        return (f"{a} ч. ложка" if a == "1" else f"{a} ч. ложки", g)
    for en, ru in SIZE:
        if m.startswith(en):
            return (f"{a} шт., {ru}", g)
    if m.startswith("fl oz"):
        return None
    for pat, ru in NOUNS:
        if re.match(pat, m):
            if ru is None:
                return None
            if a == "1":
                return (f"1 {ru}", g)
            if ru == "шт.":
                return (f"{a} шт.", g)
            if not a[0].isdigit():
                return (f"{a} {ru}", g)
            return (f"{a} × {ru}", g)
    return None


def pick_portions(fid, item, food):
    group = item["group"]
    out = []
    if fid in MANUAL_PORTIONS:
        for t in MANUAL_PORTIONS[fid]:
            d = {"ru": t[0], "g": float(t[1])}
            if len(t) < 3 or t[2]:
                d["est"] = True
            out.append(d)
    ports = food["p"]
    # жидкости: считаем по плотности из USDA (fl oz или cup)
    gpm = None
    for mod, amt, unit, g, desc in ports:
        if mod and mod.strip().lower() == "fl oz" and g:
            gpm = g / (29.5735 * (amt or 1))
            break
    if gpm is None:
        for mod, amt, unit, g, desc in ports:
            if mod and mod.strip().lower() in ("cup", "cup (8 fl oz)") and g:
                gpm = g / (236.6 * (amt or 1))
                break
    if gpm and (group == "Напитки" or fid in LIQUID_DAIRY) and fid not in ("171893",):
        if fid in SPIRITS:
            sizes = [("рюмка 50 мл", 50), ("стопка 100 мл", 100)]
        elif fid in WINES:
            sizes = [("бокал 150 мл", 150), ("бутылка 0,75 л", 750)]
        elif fid in BEERS:
            sizes = [("бокал 0,5 л", 500), ("банка 0,33 л", 330)]
        elif fid in SODAS:
            sizes = [("стакан 250 мл", 250), ("банка 0,33 л", 330), ("бутылка 0,5 л", 500)]
        elif fid in ("171891",):
            sizes = [("1 порция эспрессо 30 мл", 30)]
        else:
            sizes = [("стакан 250 мл", 250)]
        for ru, ml in sizes:
            out.append({"ru": ru, "g": round(ml * gpm, 1), "est": True})
        return out[:3]
    seen = set(x["ru"] for x in out)
    cand = []
    for mod, amt, unit, g, desc in sorted(ports, key=lambda x: len(x[0] or "")):
        t = translate_portion(mod, amt, g)
        if t and t[1] > 600:
            continue
        if t and t[0] not in seen:
            ml = (mod or "").lower()
            pr = 3
            if re.match(r"(extra )?(large|medium|small)|fruit|item|each|whole|slice|piece|breast|drumstick|thigh|wing|leg|fillet|steak|clove|date|fig|prune|egg|nut|cookie|bar|roll|muffin|doughnut|croissant|pancake|waffle|serving|sprig|stalk|head|ear|pita|tortilla|naan", ml):
                pr = 1
                if ml.startswith("medium"):
                    pr = 0
            elif re.match(r"tbsp|tablespoon|tsp|teaspoon", ml):
                pr = 2
            elif ml.startswith("cup"):
                pr = 2 if group in ("Крупы и гарниры", "Бобовые", "Молочные продукты", "Сладости") else 4
            seen.add(t[0])
            cand.append((pr, len(cand), {"ru": t[0], "g": round(float(t[1]), 1)}))
    cand.sort(key=lambda x: (x[0], x[1]))
    for _, _, p in cand:
        if len(out) >= 3:
            break
        out.append(p)
    if not out:
        dflt = GROUP_DEFAULTS[group]
        if group in ("Крупы и гарниры", "Бобовые") and item.get("state") == "сырой":
            dflt = RAW_GRAIN_DEFAULT
        out = [{"ru": ru, "g": float(g), "est": True} for ru, g in dflt]
    return out


def parse_map():
    group = None
    items = []
    for line in MAP.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("##"):
            group = line[2:].strip()
            continue
        parts = line.split("|")
        while len(parts) < 7:
            parts.append("")
        fid, slug, name_ru, name_uz, state, aliases, note = [x.strip() for x in parts[:7]]
        items.append({
            "fid": fid, "slug": slug.lower(), "name_ru": name_ru,
            "name_uz": None if name_uz in ("", "-") else name_uz,
            "group": group, "state": None if state in ("", "-") else state,
            "aliases": [a.strip() for a in aliases.split(";") if a.strip()],
            "note": note or None,
        })
    return items


def load_usda(path):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    foods = {}
    for f in data["SRLegacyFoods"]:
        n = {}
        for fn in f.get("foodNutrients", []):
            num = (fn.get("nutrient") or {}).get("number")
            if num in NUTRIENTS and fn.get("amount") is not None:
                n[num] = fn["amount"]
        por = [(p.get("modifier"), p.get("amount"), (p.get("measureUnit") or {}).get("name"),
                p.get("gramWeight"), p.get("portionDescription")) for p in f.get("foodPortions", [])]
        foods[str(f["fdcId"])] = {"d": f["description"], "n": n, "p": por}
    return foods


def r1(x):
    return None if x is None else round(float(x) + 1e-9, 1)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    usda_path = sys.argv[1]
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(here), "import")
    foods = load_usda(usda_path)
    items = parse_map()

    errors, warns, atwater = [], [], []
    for key in ("slug", "name_ru"):
        c = Counter(i[key] for i in items)
        for k, v in c.items():
            if v > 1:
                errors.append(f"дубль {key}: {k} ×{v}")
    for i in items:
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", i["slug"]):
            errors.append(f"плохой slug: {i['slug']}")

    result = []
    for i in items:
        f = foods.get(i["fid"])
        if not f:
            errors.append(f"fdcId {i['fid']} не найден ({i['name_ru']})")
            continue
        n = f["n"]
        if "208" not in n:
            errors.append(f"нет ккал у {i['fid']} {i['name_ru']}")
            continue
        rec = OrderedDict()
        rec["slug"] = i["slug"]
        rec["name_ru"] = i["name_ru"]
        rec["name_uz"] = i["name_uz"]
        rec["group"] = i["group"]
        rec["state"] = i["state"]
        for num, k in NUTRIENTS.items():
            rec[k] = r1(n.get(num))
        rec["portions"] = pick_portions(i["fid"], i, f)
        rec["usda_id"] = int(i["fid"])
        rec["usda_name"] = f["d"]
        rec["aliases"] = i["aliases"]
        rec["analog"] = bool(i["note"])
        if i["note"]:
            rec["note"] = i["note"]
        # проверка: ккал совпадают с USDA
        if abs(rec["kcal"] - float(n["208"])) > 0.05:
            errors.append(f"ккал расходятся с USDA: {i['name_ru']}")
        # проверка Атуотера
        p, fat, c = (rec["p"] or 0), (rec["f"] or 0), (rec["c"] or 0)
        calc = 4 * p + 9 * fat + 4 * c
        diff = rec["kcal"] - calc
        if abs(diff) > max(12, 0.12 * rec["kcal"]):
            atwater.append((i["name_ru"], rec["kcal"], round(calc, 1), round(diff, 1), f["d"]))
        for k in ("p", "f", "c"):
            if rec[k] is None:
                warns.append(f"нет {k} у {i['name_ru']}")
        result.append(rec)

    os.makedirs(out_dir, exist_ok=True)
    out_json = os.path.join(out_dir, f"usda-foods-ru-{DATE}.json")
    payload = OrderedDict([
        ("source", "USDA FoodData Central, SR Legacy (April 2018), CC0 1.0 — https://fdc.nal.usda.gov/"),
        ("generated", DATE),
        ("per", "100 g"),
        ("fields", "kcal, p (белки), f (жиры), c (углеводы), fiber (клетчатка), sugar (сахара); null — нет данных в USDA"),
        ("portions_note", "Порции из USDA foodPortions; стакан USDA = US cup ≈ 240 мл. est: true — порция задана вручную или пересчитана по плотности"),
        ("count", len(result)),
        ("foods", result),
    ])
    with open(out_json, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=1)

    # сводка
    by_group = Counter(r["group"] for r in result)
    order = list(OrderedDict.fromkeys(i["group"] for i in items))
    lines = [f"# Датасет калорийности продуктов — USDA SR Legacy → formada.uz ({DATE})", "",
             f"Файл: `import/usda-foods-ru-{DATE}.json` · продуктов: **{len(result)}** · скрипт: `tools/import_usda_foods.py`",
             "", "Источник: USDA FoodData Central, SR Legacy (2018-04), лицензия CC0. Значения на 100 г.", "",
             "## По группам", "", "| Группа | Продуктов |", "|---|---|"]
    for g in order:
        lines.append(f"| {g} | {by_group[g]} |")
    lines += ["", f"Аналогов (помечены `analog: true` и `note`): {sum(1 for r in result if r['analog'])}.",
              f"С узбекским названием: {sum(1 for r in result if r['name_uz'])}.",
              f"Порций всего: {sum(len(r['portions']) for r in result)}, из них оценочных (`est`): "
              f"{sum(1 for r in result for p in r['portions'] if p.get('est'))}.", "",
              "## 20 примеров", "", "| Продукт | Группа | ккал | Б | Ж | У | Порция | USDA |", "|---|---|---|---|---|---|---|---|"]
    step = max(1, len(result) // 20)
    for r in result[::step][:20]:
        pp = r["portions"][0]
        lines.append(f"| {r['name_ru']} | {r['group']} | {r['kcal']} | {r['p']} | {r['f']} | {r['c']} | "
                     f"{pp['ru']} — {pp['g']} г | {r['usda_id']} |")
    lines += ["", "## Проверки", "",
              f"- Дубли по slug и name_ru: {'нет' if not any('дубль' in e for e in errors) else 'ЕСТЬ'}.",
              f"- Калории совпадают с USDA (nutrient 208): {'да' if not any('расходятся' in e for e in errors) else 'НЕТ'}.",
              f"- Ошибки: {len(errors)}." + ("" if not errors else " " + "; ".join(errors)),
              f"- Расхождение ккал с 4Б+9Ж+4У больше 12% (и больше 12 ккал): {len(atwater)}.", ""]
    if atwater:
        lines += ["| Продукт | ккал USDA | 4Б+9Ж+4У | разница | Почему |", "|---|---|---|---|---|"]
        for name, k, calc, d, desc in atwater:
            why = "алкоголь (7 ккал/г)" if re.search(r"Alcoholic", desc) else (
                "USDA считает по своим коэффициентам Атуотера и вычитает клетчатку/полиолы" if d < 0 else
                "специфические коэффициенты USDA (органические кислоты, кофеин и т.п.)")
            lines.append(f"| {name} | {k} | {calc} | {d:+} | {why} |")
    lines += ["", "## Не нашлось в USDA (нужен другой источник)", "",
              "Компот, квас, кумыс, курт, сузьма, каймак, казы, самса/плов/лагман (блюда), девзира и другие узбекские сорта риса, "
              "подсолнечная халва, шампанское, блины тонкие, слоёное тесто (только замороженное), алыча, облепиха, шиповник, брусника, "
              "кефир 2,5% (взяты аналоги 1% и 3,2%), ряженка, варенец.", ""]
    with open(os.path.join(out_dir, "usda-foods-summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))

    print(f"продуктов: {len(result)}")
    for g in order:
        print(f"  {g}: {by_group[g]}")
    print("ошибки:", errors or "нет")
    print("предупреждения:", warns or "нет")
    print("Атуотер-исключения:", len(atwater))
    for a in atwater:
        print("  ", a)


if __name__ == "__main__":
    main()
