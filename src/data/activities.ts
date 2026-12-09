/**
 * Расход калорий на активности: страницы /ru/kaloriya/rashod/<slug>/ и /uz/kaloriya/rashod/<slug>/.
 * MET — только из 2024 Adult Compendium of Physical Activities (Herrmann S.D. и др., Journal of Sport and Health Science, 2024),
 * сайт https://pacompendium.com/ — у каждого варианта код активности оттуда. Сверено 09.12.2026.
 * Формула: ккал = MET × вес, кг × время, ч (1 MET ≈ 1 ккал на кг в час). Это оценка: реальный расход отличается на 10–20%.
 * Новая активность = новый объект ниже (код и MET — строго со страницы Compendium), страницы и sitemap появятся сами.
 */
import type { Lang } from '../i18n';

export interface ActVariant { code: string; met: number; ru: string; uz: string }
export interface Activity {
  slug: string;
  /** раздел Compendium: https://pacompendium.com/<page>/ */
  page: string;
  cat: 'walk' | 'cardio' | 'gym' | 'sport' | 'life';
  ru: { name: string; /** «сжигает бег» / «сжигают танцы» */ burns: string; /** «бега», «ходьбы» — для «30 минут бега» */ gen: string; note: string };
  uz: { name: string; /** «yugurish» — для «30 daqiqa yugurish» */ low: string; note: string };
  variants: ActVariant[];
  /** какой вариант считать «обычным» для ответа сверху */
  main: number;
}

export const ACT_CHECKED = '2026-12-09';
export const COMPENDIUM = 'https://pacompendium.com/';
export const COMPENDIUM_CITE = 'Herrmann S.D., Willis E.A., Ainsworth B.E. и др. 2024 Adult Compendium of Physical Activities. Journal of Sport and Health Science, 2024';

export const ACTIVITIES: Activity[] = [
  {
    slug: 'hodba', page: 'walking', cat: 'walk', main: 1,
    ru: { name: 'Ходьба', burns: 'сжигает ходьба', gen: 'ходьбы', note: 'Самая доступная активность: не нужен зал и форма, нагрузка на суставы небольшая. Чем быстрее шаг, тем больше расход — переход с прогулочного темпа на быстрый почти удваивает калории.' },
    uz: { name: 'Piyoda yurish', low: 'piyoda yurish', note: 'Eng oson faollik: zal ham, maxsus kiyim ham kerak emas, boʻgʻimlarga yuk kam. Qadam qancha tez boʻlsa, sarf shuncha koʻp — sayr tezligidan tez yurishga oʻtish kaloriyani deyarli ikki baravar oshiradi.' },
    variants: [
      { code: '17170', met: 3.0, ru: 'Спокойный шаг, 4 км/ч', uz: 'Sekin qadam, 4 km/soat' },
      { code: '17190', met: 3.8, ru: 'Обычный шаг, 4,5–5,5 км/ч', uz: 'Oddiy qadam, 4,5–5,5 km/soat' },
      { code: '17200', met: 4.8, ru: 'Быстрый шаг, 5,6–6,3 км/ч', uz: 'Tez qadam, 5,6–6,3 km/soat' },
      { code: '17220', met: 5.5, ru: 'Очень быстрый шаг, 6,4–7,1 км/ч', uz: 'Juda tez qadam, 6,4–7,1 km/soat' },
    ],
  },
  {
    slug: 'beg', page: 'running', cat: 'cardio', main: 1,
    ru: { name: 'Бег', burns: 'сжигает бег', gen: 'бега', note: 'Бег — один из самых «дорогих» по калориям видов нагрузки: за то же время он тратит примерно вдвое больше, чем быстрая ходьба. Новичкам лучше начинать с чередования бега и шага.' },
    uz: { name: 'Yugurish', low: 'yugurish', note: 'Yugurish — kaloriyani eng koʻp sarflaydigan mashgʻulotlardan biri: shu vaqt ichida tez yurishdan taxminan ikki baravar koʻp yoqadi. Yangi boshlaganlar yugurish va yurishni almashtirib boshlagani maʼqul.' },
    variants: [
      { code: '12020', met: 7.5, ru: 'Трусца, свой темп', uz: 'Yengil yugurish, oʻz tezligida' },
      { code: '12030', met: 8.5, ru: 'Бег 8 км/ч', uz: 'Yugurish 8 km/soat' },
      { code: '12050', met: 9.3, ru: 'Бег 10 км/ч', uz: 'Yugurish 10 km/soat' },
      { code: '12080', met: 11.8, ru: 'Бег 12 км/ч', uz: 'Yugurish 12 km/soat' },
    ],
  },
  {
    slug: 'velosiped', page: 'bicycling', cat: 'cardio', main: 1,
    ru: { name: 'Езда на велосипеде', burns: 'сжигает езда на велосипеде', gen: 'езды на велосипеде', note: 'Велосипед почти не нагружает колени и позволяет долго держать умеренный темп. Расход сильно зависит от скорости, подъёмов и ветра.' },
    uz: { name: 'Velosipedda yurish', low: 'velosipedda yurish', note: 'Velosiped tizzaga deyarli yuk bermaydi va oʻrtacha tezlikni uzoq ushlab turish mumkin. Sarf tezlik, balandliklar va shamolga kuchli bogʻliq.' },
    variants: [
      { code: '01015', met: 4.3, ru: 'Легко, прогулочный темп', uz: 'Yengil, sayr tezligida' },
      { code: '01016', met: 7.0, ru: 'Средний темп', uz: 'Oʻrtacha tezlik' },
      { code: '01017', met: 9.0, ru: 'Быстро, с усилием', uz: 'Tez, kuch bilan' },
    ],
  },
  {
    slug: 'velotrenazher', page: 'bicycling', cat: 'gym', main: 1,
    ru: { name: 'Велотренажёр', burns: 'сжигает велотренажёр', gen: 'на велотренажёре', note: 'На тренажёре мощность видно на экране в ваттах — по ней удобно выбрать строку таблицы. 90–100 Вт — уверенный темп для обычного человека.' },
    uz: { name: 'Velotrenajyor', low: 'velotrenajyorda mashq', note: 'Trenajyorda quvvat ekranda vattlarda koʻrinadi — jadvaldan qatorni shunga qarab tanlash qulay. 90–100 Vt — oddiy odam uchun ishonchli surʼat.' },
    variants: [
      { code: '01214', met: 4.0, ru: 'Лёгкое усилие, 50 Вт', uz: 'Yengil, 50 Vt' },
      { code: '01220', met: 6.0, ru: 'Умеренно, 90–100 Вт', uz: 'Oʻrtacha, 90–100 Vt' },
      { code: '01200', met: 6.8, ru: 'Обычная тренировка', uz: 'Oddiy mashgʻulot' },
      { code: '01228', met: 8.0, ru: 'Интенсивно, 126–150 Вт', uz: 'Jadal, 126–150 Vt' },
    ],
  },
  {
    slug: 'plavanie', page: 'water-activities', cat: 'cardio', main: 0,
    ru: { name: 'Плавание', burns: 'сжигает плавание', gen: 'плавания', note: 'Вода держит вес тела, поэтому плавание подходит при лишнем весе и проблемах с суставами. Спокойное плавание тратит заметно меньше, чем тренировочный кроль.' },
    uz: { name: 'Suzish', low: 'suzish', note: 'Suv tana vaznini koʻtarib turadi, shuning uchun suzish ortiqcha vazn va boʻgʻim muammolarida mos keladi. Sekin suzish mashq tarzidagi krolga qaraganda ancha kam sarflaydi.' },
    variants: [
      { code: '18310', met: 6.0, ru: 'Спокойно, не на дорожке', uz: 'Sekin, yoʻlakda emas' },
      { code: '18265', met: 5.3, ru: 'Брасс, для себя', uz: 'Brass, oʻzi uchun' },
      { code: '18292', met: 5.8, ru: 'Кроль медленно', uz: 'Krol, sekin' },
      { code: '18290', met: 8.0, ru: 'Кроль в среднем темпе', uz: 'Krol, oʻrtacha tezlikda' },
    ],
  },
  {
    slug: 'skakalka', page: 'conditioning-exercise', cat: 'cardio', main: 0,
    ru: { name: 'Прыжки на скакалке', burns: 'сжигает скакалка', gen: 'прыжков на скакалке', note: 'Скакалка даёт высокий расход за короткое время, но мало кто выдерживает 30 минут без пауз. В таблице — время чистых прыжков.' },
    uz: { name: 'Arqon sakrash', low: 'arqon sakrash', note: 'Arqon qisqa vaqtda koʻp kaloriya sarflaydi, lekin 30 daqiqa toʻxtamasdan sakrashga kam odam chidaydi. Jadvalda — faqat sakrash vaqti.' },
    variants: [
      { code: '02068', met: 11.0, ru: 'Прыжки на скакалке, обычный темп', uz: 'Arqon sakrash, oddiy tezlikda' },
      { code: '02069', met: 9.0, ru: '120 прыжков в минуту', uz: 'Daqiqasiga 120 sakrash' },
    ],
  },
  {
    slug: 'lestnica', page: 'walking', cat: 'walk', main: 1,
    ru: { name: 'Подъём по лестнице', burns: 'сжигает подъём по лестнице', gen: 'подъёма по лестнице', note: 'Лестница в подъезде — бесплатный тренажёр: подъём тратит почти вдвое больше, чем ходьба по ровному. Спуск считается отдельно и тратит меньше.' },
    uz: { name: 'Zinapoyadan chiqish', low: 'zinapoyadan chiqish', note: 'Uydagi zinapoya — bepul trenajyor: yuqoriga chiqish tekis yurishdan deyarli ikki baravar koʻp sarflaydi. Pastga tushish alohida hisoblanadi va kamroq sarflaydi.' },
    variants: [
      { code: '17133', met: 4.5, ru: 'Медленно', uz: 'Sekin' },
      { code: '17131', met: 6.8, ru: 'Обычный темп', uz: 'Oddiy tezlik' },
      { code: '17134', met: 9.3, ru: 'Быстро, по одной ступеньке', uz: 'Tez, bitta zinadan' },
      { code: '17070', met: 3.5, ru: 'Спуск по лестнице', uz: 'Zinadan tushish' },
    ],
  },
  {
    slug: 'ellipsoid', page: 'conditioning-exercise', cat: 'gym', main: 0,
    ru: { name: 'Эллипсоид', burns: 'сжигает эллипсоид', gen: 'на эллипсоиде', note: 'Эллиптический тренажёр похож на бег без ударной нагрузки. Цифры калорий на экране тренажёра часто завышены — таблица ниже ближе к реальности.' },
    uz: { name: 'Ellips trenajyori', low: 'ellips trenajyorida mashq', note: 'Ellips trenajyori zarbasiz yugurishga oʻxshaydi. Trenajyor ekranidagi kaloriya koʻpincha oshirib koʻrsatiladi — quyidagi jadval haqiqatga yaqinroq.' },
    variants: [
      { code: '02048', met: 5.0, ru: 'Умеренное усилие', uz: 'Oʻrtacha kuch' },
      { code: '02049', met: 9.0, ru: 'Интенсивно', uz: 'Jadal' },
    ],
  },
  {
    slug: 'grebnoy-trenazher', page: 'conditioning-exercise', cat: 'gym', main: 0,
    ru: { name: 'Гребной тренажёр', burns: 'сжигает гребной тренажёр', gen: 'на гребном тренажёре', note: 'Гребля работает ногами, спиной и руками сразу. Мощность в ваттах видна на экране — по ней выбирайте строку.' },
    uz: { name: 'Eshkak trenajyori', low: 'eshkak trenajyorida mashq', note: 'Eshkak eshish oyoq, orqa va qoʻllarni birga ishlatadi. Quvvat ekranda vattlarda koʻrinadi — qatorni shunga qarab tanlang.' },
    variants: [
      { code: '02071', met: 5.0, ru: 'Умеренно, до 100 Вт', uz: 'Oʻrtacha, 100 Vt gacha' },
      { code: '02072', met: 7.5, ru: 'Интенсивно, 100–149 Вт', uz: 'Jadal, 100–149 Vt' },
      { code: '02073', met: 11.0, ru: 'Очень интенсивно, 150–199 Вт', uz: 'Juda jadal, 150–199 Vt' },
    ],
  },
  {
    slug: 'silovaya-trenirovka', page: 'conditioning-exercise', cat: 'gym', main: 0,
    ru: { name: 'Силовая тренировка', burns: 'сжигает силовая тренировка', gen: 'силовой тренировки', note: 'Сама силовая тратит меньше, чем кардио, — много времени уходит на отдых между подходами. Её польза в другом: мышцы, сила и форма тела при похудении.' },
    uz: { name: 'Kuch mashqlari', low: 'kuch mashqlari', note: 'Kuch mashqining oʻzi kardiodan kamroq sarflaydi — koʻp vaqt yondashuvlar orasidagi dam olishga ketadi. Uning foydasi boshqa: ozishda mushak, kuch va qomat saqlanadi.' },
    variants: [
      { code: '02054', met: 3.5, ru: 'Обычная: 8–15 повторов, несколько упражнений', uz: 'Oddiy: 8–15 takror, bir necha mashq' },
      { code: '02052', met: 5.0, ru: 'Приседания, становая тяга', uz: 'Oʻtirib-turish, stanovaya tortish' },
      { code: '02050', met: 6.0, ru: 'Тяжёлая: бодибилдинг, пауэрлифтинг', uz: 'Ogʻir: bodibilding, pauerlifting' },
    ],
  },
  {
    slug: 'hiit', page: 'conditioning-exercise', cat: 'cardio', main: 1,
    ru: { name: 'Интервальная тренировка (HIIT)', burns: 'сжигает HIIT-тренировка', gen: 'HIIT-тренировки', note: 'Берпи, прыжки, «альпинист», табата — короткие отрезки на пределе и отдых. Расход высокий, но и восстановление нужно больше, 2–3 раза в неделю достаточно.' },
    uz: { name: 'Intervalli mashq (HIIT)', low: 'HIIT mashqi', note: 'Berpi, sakrashlar, «alpinist», tabata — kuch bilan qisqa boʻlaklar va dam. Sarf yuqori, lekin tiklanish ham koʻproq kerak, haftasiga 2–3 marta yetarli.' },
    variants: [
      { code: '02210', met: 7.0, ru: 'Умеренный темп', uz: 'Oʻrtacha tezlik' },
      { code: '02214', met: 11.0, ru: 'Берпи, табата, на пределе', uz: 'Berpi, tabata, kuch bilan' },
    ],
  },
  {
    slug: 'domashnyaya-trenirovka', page: 'conditioning-exercise', cat: 'gym', main: 0,
    ru: { name: 'Домашняя тренировка', burns: 'сжигает домашняя тренировка', gen: 'домашней тренировки', note: 'Приседания, выпады, отжимания, скручивания с весом своего тела. Чем меньше отдыха между упражнениями, тем выше расход.' },
    uz: { name: 'Uyda mashq', low: 'uyda mashq', note: 'Oʻz vazni bilan oʻtirib-turish, hamla, otjimaniye, buralish. Mashqlar orasida dam qancha kam boʻlsa, sarf shuncha yuqori.' },
    variants: [
      { code: '02056', met: 3.0, ru: 'Обычный темп', uz: 'Oddiy tezlik' },
      { code: '02057', met: 6.5, ru: 'Высокая интенсивность', uz: 'Yuqori jadallik' },
      { code: '02032', met: 6.0, ru: 'Круговая тренировка с весом тела', uz: 'Oʻz vazni bilan aylanma mashq' },
    ],
  },
  {
    slug: 'yoga', page: 'conditioning-exercise', cat: 'gym', main: 0,
    ru: { name: 'Йога', burns: 'сжигает йога', gen: 'йоги', note: 'Обычная йога тратит немного — примерно как медленная прогулка. Её берут ради гибкости, спины и сна, а не ради калорий. Силовые стили тратят больше.' },
    uz: { name: 'Yoga', low: 'yoga', note: 'Oddiy yoga kam sarflaydi — taxminan sekin sayr kabi. Uni kaloriya uchun emas, egiluvchanlik, orqa va uyqu uchun qilishadi. Kuchli uslublar koʻproq sarflaydi.' },
    variants: [
      { code: '02175', met: 2.3, ru: 'Йога, в целом', uz: 'Yoga, umumiy' },
      { code: '02185', met: 2.7, ru: 'Виньяса', uz: 'Vinyasa' },
      { code: '02155', met: 3.0, ru: 'Горячая йога', uz: 'Issiq yoga' },
      { code: '02160', met: 4.0, ru: 'Пауэр-йога', uz: 'Pauer-yoga' },
    ],
  },
  {
    slug: 'pilates', page: 'conditioning-exercise', cat: 'gym', main: 0,
    ru: { name: 'Пилатес', burns: 'сжигает пилатес', gen: 'пилатеса', note: 'Пилатес укрепляет мышцы корпуса и осанку, но по калориям это лёгкая нагрузка. Для расхода его хорошо дополнять ходьбой.' },
    uz: { name: 'Pilates', low: 'pilates', note: 'Pilates tana markazi mushaklari va qaddi-qomatni mustahkamlaydi, lekin kaloriya boʻyicha bu yengil yuk. Sarf uchun uni piyoda yurish bilan toʻldirish yaxshi.' },
    variants: [
      { code: '02105', met: 2.8, ru: 'Пилатес, в целом', uz: 'Pilates, umumiy' },
      { code: '02103', met: 1.8, ru: 'Классический на коврике', uz: 'Gilamchada klassik' },
    ],
  },
  {
    slug: 'aerobika', page: 'conditioning-exercise', cat: 'cardio', main: 0,
    ru: { name: 'Аэробика', burns: 'сжигает аэробика', gen: 'аэробики', note: 'Групповые занятия под музыку держат темп за вас — так проще не бросить. Степ с высокой платформой тратит больше всего.' },
    uz: { name: 'Aerobika', low: 'aerobika', note: 'Musiqa ostidagi guruh mashgʻulotlari tezlikni siz uchun ushlab turadi — shunday tashlamaslik osonroq. Baland platformali step eng koʻp sarflaydi.' },
    variants: [
      { code: '02000', met: 7.3, ru: 'Аэробика, в целом', uz: 'Aerobika, umumiy' },
      { code: '02005', met: 4.8, ru: 'Без прыжков, умеренно', uz: 'Sakrashsiz, oʻrtacha' },
      { code: '02006', met: 8.0, ru: 'С прыжками, интенсивно', uz: 'Sakrash bilan, jadal' },
      { code: '02003', met: 9.0, ru: 'Степ, платформа 25–30 см', uz: 'Step, 25–30 sm platforma' },
    ],
  },
  {
    slug: 'tancy', page: 'dancing', cat: 'life', main: 0,
    ru: { name: 'Танцы', burns: 'сжигают танцы', gen: 'танцев', note: 'Расход очень разный: медленный танец — как прогулка, энергичный танец на свадьбе или в клубе — как бег трусцой.' },
    uz: { name: 'Raqs', low: 'raqs', note: 'Sarf juda turlicha: sekin raqs — sayr kabi, toʻyda yoki klubda gʻayrat bilan raqs — yengil yugurish kabi.' },
    variants: [
      { code: '03025', met: 4.5, ru: 'Народные и восточные танцы', uz: 'Xalq va sharq raqslari' },
      { code: '03040', met: 3.0, ru: 'Медленный танец', uz: 'Sekin raqs' },
      { code: '03031', met: 9.8, ru: 'Энергично: клуб, дискотека, народные', uz: 'Gʻayrat bilan: klub, diskoteka, xalq raqslari' },
    ],
  },
  {
    slug: 'futbol', page: 'sports', cat: 'sport', main: 0,
    ru: { name: 'Футбол', burns: 'сжигает футбол', gen: 'футбола', note: 'Любительский футбол с друзьями — это рывки, бег и остановки. В таблице — время в игре, без перерывов на скамейке.' },
    uz: { name: 'Futbol', low: 'futbol', note: 'Doʻstlar bilan havaskor futbol — siltanishlar, yugurish va toʻxtashlar. Jadvalda — oʻyindagi vaqt, skameykadagi tanaffuslarsiz.' },
    variants: [
      { code: '15610', met: 7.0, ru: 'Любительская игра', uz: 'Havaskor oʻyin' },
      { code: '15605', met: 9.5, ru: 'Соревновательная игра', uz: 'Musobaqa oʻyini' },
    ],
  },
  {
    slug: 'basketbol', page: 'sports', cat: 'sport', main: 0,
    ru: { name: 'Баскетбол', burns: 'сжигает баскетбол', gen: 'баскетбола', note: 'Много прыжков и коротких ускорений. Просто бросать мяч в кольцо тратит заметно меньше, чем играть.' },
    uz: { name: 'Basketbol', low: 'basketbol', note: 'Koʻp sakrash va qisqa tezlanishlar. Shunchaki halqaga toʻp otish oʻynashdan ancha kam sarflaydi.' },
    variants: [
      { code: '15055', met: 7.5, ru: 'Баскетбол, в целом', uz: 'Basketbol, umumiy' },
      { code: '15040', met: 8.0, ru: 'Игра', uz: 'Oʻyin' },
      { code: '15070', met: 5.0, ru: 'Броски в кольцо', uz: 'Halqaga otish' },
    ],
  },
  {
    slug: 'voleybol', page: 'sports', cat: 'sport', main: 0,
    ru: { name: 'Волейбол', burns: 'сжигает волейбол', gen: 'волейбола', note: 'Обычный дворовый волейбол — лёгкая нагрузка, пляжный на песке тратит в 2–3 раза больше.' },
    uz: { name: 'Voleybol', low: 'voleybol', note: 'Oddiy hovli voleyboli — yengil yuk, qumdagi plyaj voleyboli 2–3 baravar koʻp sarflaydi.' },
    variants: [
      { code: '15720', met: 3.0, ru: 'Любительский, 6–9 человек', uz: 'Havaskor, 6–9 kishi' },
      { code: '15711', met: 6.0, ru: 'Соревновательный, в зале', uz: 'Musobaqa, zalda' },
      { code: '15725', met: 8.0, ru: 'Пляжный, на песке', uz: 'Plyaj, qumda' },
    ],
  },
  {
    slug: 'tennis', page: 'sports', cat: 'sport', main: 0,
    ru: { name: 'Теннис', burns: 'сжигает теннис', gen: 'тенниса', note: 'Одиночная игра тратит больше парной: бегать по корту приходится одному.' },
    uz: { name: 'Tennis', low: 'tennis', note: 'Yakka oʻyin juftlik oʻyinidan koʻproq sarflaydi: kortda bir oʻzingiz yugurasiz.' },
    variants: [
      { code: '15675', met: 6.8, ru: 'Теннис, умеренно', uz: 'Tennis, oʻrtacha' },
      { code: '15690', met: 8.0, ru: 'Одиночная игра', uz: 'Yakka oʻyin' },
      { code: '15685', met: 4.5, ru: 'Парная игра', uz: 'Juftlik oʻyini' },
    ],
  },
  {
    slug: 'nastolnyy-tennis', page: 'sports', cat: 'sport', main: 0,
    ru: { name: 'Настольный теннис', burns: 'сжигает настольный теннис', gen: 'настольного тенниса', note: 'Лёгкая по калориям, но быстрая игра: тренирует реакцию и координацию.' },
    uz: { name: 'Stol tennisi', low: 'stol tennisi', note: 'Kaloriya boʻyicha yengil, lekin tez oʻyin: reaksiya va muvofiqlikni mashq qildiradi.' },
    variants: [{ code: '15660', met: 4.0, ru: 'Настольный теннис', uz: 'Stol tennisi' }],
  },
  {
    slug: 'badminton', page: 'sports', cat: 'sport', main: 0,
    ru: { name: 'Бадминтон', burns: 'сжигает бадминтон', gen: 'бадминтона', note: 'Во дворе с воланом — лёгкая нагрузка, настоящий матч на корте — одна из самых интенсивных игр с ракеткой.' },
    uz: { name: 'Badminton', low: 'badminton', note: 'Hovlida volan bilan — yengil yuk, kortdagi haqiqiy oʻyin — raketkali eng jadal oʻyinlardan biri.' },
    variants: [
      { code: '15030', met: 5.5, ru: 'Для себя, одиночка и пары', uz: 'Oʻzi uchun, yakka va juftlik' },
      { code: '15025', met: 9.0, ru: 'Соревновательный матч', uz: 'Musobaqa oʻyini' },
    ],
  },
  {
    slug: 'boks', page: 'sports', cat: 'sport', main: 0,
    ru: { name: 'Бокс', burns: 'сжигает бокс', gen: 'бокса', note: 'Работа на мешке в спокойном темпе тратит умеренно, спарринг и бой в ринге — очень много.' },
    uz: { name: 'Boks', low: 'boks', note: 'Qopda xotirjam surʼatda ishlash oʻrtacha sarflaydi, sparring va ringdagi jang — juda koʻp.' },
    variants: [
      { code: '15110', met: 5.8, ru: 'Работа на мешке', uz: 'Qopda ishlash' },
      { code: '15120', met: 7.8, ru: 'Спарринг', uz: 'Sparring' },
      { code: '15100', met: 12.3, ru: 'Бой в ринге', uz: 'Ringda jang' },
    ],
  },
  {
    slug: 'borba', page: 'sports', cat: 'sport', main: 0,
    ru: { name: 'Борьба и единоборства', burns: 'сжигают борьба и единоборства', gen: 'борьбы', note: 'Кураш, дзюдо, вольная борьба, карате — одни из самых затратных занятий: работает всё тело.' },
    uz: { name: 'Kurash va yakkakurashlar', low: 'kurash', note: 'Kurash, dzyudo, erkin kurash, karate — eng koʻp kuch talab qiladigan mashgʻulotlardan: butun tana ishlaydi.' },
    variants: [
      { code: '15730', met: 6.0, ru: 'Борьба, соревновательная схватка', uz: 'Kurash, musobaqa bellashuvi' },
      { code: '15430', met: 10.3, ru: 'Дзюдо, карате, кикбоксинг, средний темп', uz: 'Dzyudo, karate, kikboksing, oʻrtacha tezlik' },
      { code: '15425', met: 5.3, ru: 'Единоборства, новичок, медленно', uz: 'Yakkakurash, yangi boshlovchi, sekin' },
    ],
  },
  {
    slug: 'pohod', page: 'walking', cat: 'walk', main: 0,
    ru: { name: 'Поход в горы', burns: 'сжигает поход в горы', gen: 'похода', note: 'Чимган, Бельдерсай, Арашан: подъём по тропе тратит гораздо больше, чем ходьба по городу. С рюкзаком расход ещё выше.' },
    uz: { name: 'Togʻda piyoda sayr', low: 'togʻda piyoda sayr', note: 'Chimyon, Beldersoy, Arashon: soʻqmoqdan yuqoriga chiqish shahar boʻylab yurishdan ancha koʻp sarflaydi. Ryukzak bilan sarf yanada yuqori.' },
    variants: [
      { code: '17082', met: 5.3, ru: 'Обычный шаг по холмам, без груза', uz: 'Tepaliklarda oddiy qadam, yuksiz' },
      { code: '17080', met: 6.0, ru: 'Поход по пересечённой местности', uz: 'Notekis joyda sayr' },
      { code: '17012', met: 7.8, ru: 'Поход с рюкзаком', uz: 'Ryukzak bilan sayr' },
    ],
  },
  {
    slug: 'uborka', page: 'home-activities', cat: 'life', main: 0,
    ru: { name: 'Уборка дома', burns: 'сжигает уборка', gen: 'уборки', note: 'Генеральная уборка — вполне себе физическая нагрузка, сравнимая с обычной ходьбой.' },
    uz: { name: 'Uy yigʻishtirish', low: 'uy yigʻishtirish', note: 'Katta tozalash — oddiy piyoda yurish bilan teng jismoniy yuk.' },
    variants: [
      { code: '05030', met: 3.3, ru: 'Уборка, в целом', uz: 'Tozalash, umumiy' },
      { code: '05021', met: 3.5, ru: 'Мытьё полов', uz: 'Pol yuvish' },
      { code: '05040', met: 2.5, ru: 'Лёгкая: прибраться, сменить бельё', uz: 'Yengil: yigʻishtirish, choyshab almashtirish' },
    ],
  },
  {
    slug: 'shahmaty', page: 'miscellaneous', cat: 'life', main: 0,
    ru: { name: 'Шахматы', burns: 'сжигают шахматы', gen: 'игры в шахматы', note: 'Партия за доской по калориям — почти как отдых сидя. Но профессионалы на турнирах устают всерьёз: долгие партии требуют выносливости, поэтому гроссмейстеры тренируются физически.' },
    uz: { name: 'Shaxmat', low: 'shaxmat oʻyini', note: 'Taxta ortidagi partiya kaloriya boʻyicha — deyarli oʻtirib dam olish kabi. Lekin turnirda professionallar jiddiy charchaydi: uzoq partiyalar chidamlilik talab qiladi, shuning uchun grossmeysterlar jismoniy mashq ham qiladi.' },
    variants: [{ code: '09013', met: 1.5, ru: 'Партия в шахматы, сидя', uz: 'Shaxmat partiyasi, oʻtirib' }],
  },
];

export const actBySlug = Object.fromEntries(ACTIVITIES.map((a) => [a.slug, a]));
/** ккал за минуты: MET × вес × часы, округляем до 5 */
export const burn = (met: number, kg: number, min: number) => Math.round((met * kg * (min / 60)) / 5) * 5;
export const mainMet = (a: Activity) => a.variants[a.main].met;
export const compendiumUrl = (a: Activity) => `${COMPENDIUM}${a.page}/`;
export const CAT: Record<Activity['cat'], Record<Lang, string>> = {
  walk: { ru: 'Ходьба', uz: 'Yurish' },
  cardio: { ru: 'Кардио', uz: 'Kardio' },
  gym: { ru: 'Зал и дом', uz: 'Zal va uy' },
  sport: { ru: 'Игры и единоборства', uz: 'Oʻyinlar va yakkakurashlar' },
  life: { ru: 'Быт и досуг', uz: 'Turmush va hordiq' },
};
