// 21.12.2026 SEO: страницы-ответы на частые вопросы под калькуляторами.
// Адрес: /{lang}/kalkulyator/{calc}/{slug}/. Цифры считаются здесь же, тексты — без воды:
// первым абзацем прямой ответ, потом таблица, потом пояснение и ссылка на калькулятор.
import type { Lang } from './i18n';

type Tbl = { h2: string; intro?: string; head: string[]; rows: (string | number)[][]; after?: string };
type Text = { title: string; h1: string; desc: string; answer: string; tables: Tbl[]; text: string[]; faq: { q: string; a: string }[]; cta: string };
export type Question = { calc: string; slug: string; ru: Text; uz: Text };

const fx = (n: number, d = 0) => n.toLocaleString('ru-RU', { maximumFractionDigits: d, minimumFractionDigits: d });
const r50 = (n: number) => fx(Math.round(n / 50) * 50);
const kg = (l: Lang) => (l === 'ru' ? 'кг' : 'kg');
const sm = (l: Lang) => (l === 'ru' ? 'см' : 'sm');

const bmiRows = (l: Lang, hs: number[]) => hs.map((h) => { const m = (h / 100) ** 2; return [`${h} ${sm(l)}`, `${fx(18.5 * m)}–${fx(24.9 * m)} ${kg(l)}`, `${fx(25 * m)} ${kg(l)}`, `${fx(30 * m)} ${kg(l)}`]; });
// 25.12: вес по росту и возрасту — 18–64 лет по ВОЗ (18,5–24,9), 65+ — диапазон ИМТ 22–27, который берут многие гериатры
const bmiAgeRows = (l: Lang, hs: number[]) => hs.map((h) => { const m = (h / 100) ** 2; return [`${h} ${sm(l)}`, `${fx(18.5 * m)}–${fx(24.9 * m)} ${kg(l)}`, `${fx(22 * m)}–${fx(27 * m)} ${kg(l)}`, `${fx(21.7 * m)} ${kg(l)}`]; });
const bmiAgeHead = (l: Lang) => (l === 'ru' ? ['Рост', '18–64 лет', '65 лет и старше', 'Середина нормы (ИМТ 21,7)'] : ['Boʻy', '18–64 yosh', '65 yosh va undan katta', 'Meʼyor oʻrtasi (TVI 21,7)']);
const bmiHead = (l: Lang) => (l === 'ru' ? ['Рост', 'Норма веса', 'Лишний вес от', 'Ожирение от'] : ['Boʻy', 'Meʼyoriy vazn', 'Ortiqcha vazn', 'Semizlik']);
const bmiScale = (l: Lang): Tbl => ({
  h2: l === 'ru' ? 'Шкала ИМТ ВОЗ' : 'JSST TVI shkalasi',
  head: l === 'ru' ? ['ИМТ', 'Что значит'] : ['TVI', 'Nimani anglatadi'],
  rows: l === 'ru'
    ? [['меньше 18,5', 'Недостаток веса'], ['18,5–24,9', 'Норма'], ['25–29,9', 'Лишний вес'], ['30–34,9', 'Ожирение 1 степени'], ['35–39,9', 'Ожирение 2 степени'], ['40 и больше', 'Ожирение 3 степени']]
    : [['18,5 dan kam', 'Vazn yetishmasligi'], ['18,5–24,9', 'Meʼyor'], ['25–29,9', 'Ortiqcha vazn'], ['30–34,9', '1-darajali semizlik'], ['35–39,9', '2-darajali semizlik'], ['40 va undan koʻp', '3-darajali semizlik']],
});

// Миффлин — Сан Жеор
const bmr = (w: number, h: number, a: number, male: boolean) => 10 * w + 6.25 * h - 5 * a + (male ? 5 : -161);
const kcalHead = (l: Lang) => (l === 'ru' ? ['Возраст', 'Мало движения', '1–3 тренировки в неделю', '3–5 тренировок', 'Для похудения'] : ['Yosh', 'Kam harakat', 'Haftasiga 1–3 mashq', '3–5 mashq', 'Ozish uchun']);
const kcalAge = (l: Lang, w: number, h: number, male: boolean) => [20, 30, 40, 50, 60, 70].map((a) => { const b = bmr(w, h, a, male); return [l === 'ru' ? `${a} лет` : `${a} yosh`, r50(b * 1.2), r50(b * 1.375), r50(b * 1.55), r50(b * 1.375 * 0.85)]; });
const kcalW = (l: Lang, ws: number[], h: number, male: boolean) => ws.map((w) => { const b = bmr(w, h, 30, male); return [`${w} ${kg(l)}`, r50(b * 1.2), r50(b * 1.375), r50(b * 1.55), r50(b * 1.375 * 0.85)]; });


// идеальный вес: Девайн, Робинсон, Миллер (как в калькуляторе idealnyy-ves); дюймы сверх 5 футов
const inch = (h: number) => h / 2.54 - 60;
const IW = { f: [[45.5, 2.3], [49, 1.7], [53.1, 1.36]], m: [[50, 2.3], [52, 1.9], [56.2, 1.41]] };
const idealRows = (l: Lang, hs: number[], male: boolean) => hs.map((h) => { const m = (h / 100) ** 2; const v = IW[male ? 'm' : 'f'].map(([a, b]) => a + b * inch(h)); return [`${h} ${sm(l)}`, `${fx(Math.min(...v))}–${fx(Math.max(...v))} ${kg(l)}`, `${fx(18.5 * m)}–${fx(24.9 * m)} ${kg(l)}`, `${fx(22 * m)}–${fx(27 * m)} ${kg(l)}`]; });
const idealHead = (l: Lang) => (l === 'ru' ? ['Рост', 'Идеальный вес по формулам', 'Здоровый вес (ИМТ 18,5–24,9)', 'После 65 лет (ИМТ 22–27)'] : ['Boʻy', 'Formulalar boʻyicha ideal vazn', 'Sogʻlom vazn (TVI 18,5–24,9)', '65 yoshdan keyin (TVI 22–27)']);
const FW = [150, 155, 158, 160, 163, 165, 168, 170, 173, 175, 178, 180];
const MW = [160, 165, 168, 170, 173, 175, 178, 180, 183, 185, 188, 190, 195];
const defRows = (l: Lang) => [1600, 1800, 2000, 2200, 2400, 2600, 2800, 3000].map((n) => [`${fx(n)} ${l === 'ru' ? 'ккал' : 'kkal'}`, r50(n * 0.85), r50(n * 0.8), `${fx((n * 0.15 * 7) / 7700, 2)}–${fx((n * 0.2 * 7) / 7700, 2)} ${kg(l)}`]);

export const QUESTIONS: Question[] = [
  {
    calc: 'imt', slug: 'zhenshchiny',
    ru: {
      title: 'Таблица роста и веса для женщин по возрасту: норма | Formada',
      h1: 'Таблица роста и веса для женщин: норма по возрасту',
      desc: 'Норма веса женщины при росте 165 см — 50–68 кг (ИМТ 18,5–24,9), после 65 лет — 60–74 кг. Таблица роста и веса от 145 до 185 см.',
      answer: 'Норма веса для женщины 18–64 лет — когда ИМТ от 18,5 до 24,9: при росте 160 см это 47–64 кг, при 165 см — 50–68 кг, при 170 см — 53–72 кг. После 65 лет многие врачи считают нормой ИМТ 22–27, то есть при росте 165 см — 60–74 кг.',
      tables: [
        { h2: 'Таблица роста и веса для женщин по возрасту', intro: 'До 65 лет — норма ВОЗ (ИМТ 18,5–24,9). После 65 лет — ИМТ 22–27, его берут многие гериатры. Середина нормы — ориентир, а не цель.', head: bmiAgeHead('ru'), rows: bmiAgeRows('ru', [145, 150, 153, 155, 158, 160, 163, 165, 168, 170, 173, 175, 178, 180, 185]) },
        { h2: 'Норма веса по росту для женщин', intro: 'Вес, при котором ИМТ попадает в норму 18,5–24,9.', head: bmiHead('ru'), rows: bmiRows('ru', [150, 155, 158, 160, 163, 165, 168, 170, 173, 175, 178, 180]) },
        bmiScale('ru'),
      ],
      text: [
        'Зависит ли норма от возраста? По ВОЗ — нет: 18,5–24,9 для всех взрослых от 18 лет. После 65 лет многие врачи считают нормой ИМТ 22–27: небольшой запас веса защищает при болезнях и переломах.',
        'ИМТ не видит, из чего состоит вес. У женщины, которая занимается силовыми, ИМТ может быть 26 при подтянутой фигуре. Точнее смотреть процент жира и обхват талии: у женщин риски растут при талии больше 80 см.',
        'При беременности и кормлении ИМТ не используют — норму набора веса считает врач.',
      ],
      faq: [
        { q: 'Какой ИМТ нормальный для женщины 40 лет?', a: 'Тот же, что и в 20: 18,5–24,9. Шкала ВОЗ не делит взрослых по возрасту.' },
        { q: 'ИМТ 25 у женщины — это много?', a: 'Это нижняя граница лишнего веса. Если талия меньше 80 см и вы тренируетесь, повода для тревоги обычно нет.' },
        { q: 'Какой вес нормальный при росте 160 см?', a: 'От 47 до 64 кг — в этом диапазоне ИМТ 18,5–24,9.' },
        { q: 'Какая норма роста и веса для девушки?', a: 'С 18 лет — та же, что для взрослой женщины: ИМТ 18,5–24,9. Например, при росте 158 см это 46–62 кг. До 18 лет считают по таблицам ВОЗ для детей и подростков с учётом возраста.' },
        { q: 'Какой вес нормальный для женщины после 60 лет?', a: 'До 65 лет — по обычной шкале ВОЗ. После 65 многие врачи считают нормой ИМТ 22–27: при росте 160 см это 56–69 кг. Расчёт не заменяет врача.' },
      ],
      cta: 'Посчитать свой ИМТ',
    },
    uz: {
      title: 'Ayollar uchun boy va vazn jadvali yoshga qarab | Formada',
      h1: 'Ayollar uchun TVI meʼyori',
      desc: 'Ayollar uchun tana vazni indeksi meʼyori — 18,5–24,9. 150–180 sm boʻy uchun meʼyoriy vazn jadvali, 65 yoshdan keyin nima oʻzgaradi.',
      answer: 'Katta yoshdagi ayol uchun TVI meʼyori — 18,5 dan 24,9 gacha. JSST shkalasi ayollar va erkaklar uchun bir xil, yoshga bogʻliq emas. 165 sm boʻy uchun bu 50–68 kg.',
      tables: [
        { h2: 'Ayollar uchun boʻy va vazn jadvali yoshga koʻra', intro: '65 yoshgacha — JSST meʼyori (TVI 18,5–24,9). 65 yoshdan keyin — TVI 22–27, uni koʻp geriatrlar qoʻllaydi.', head: bmiAgeHead('uz'), rows: bmiAgeRows('uz', [145, 150, 153, 155, 158, 160, 163, 165, 168, 170, 173, 175, 178, 180, 185]) },
        { h2: 'Ayollar uchun boʻyga koʻra meʼyoriy vazn', intro: 'TVI 18,5–24,9 oraligʻiga tushadigan vazn.', head: bmiHead('uz'), rows: bmiRows('uz', [150, 155, 158, 160, 163, 165, 168, 170, 173, 175, 178, 180]) },
        bmiScale('uz'),
      ],
      text: [
        'Meʼyor yoshga bogʻliqmi? JSST boʻyicha yoʻq: 18 yoshdan katta hamma uchun 18,5–24,9. 65 yoshdan keyin koʻp shifokorlar 22–27 ni meʼyor deb hisoblaydi.',
        'TVI vazn nimadan iboratligini koʻrmaydi. Kuch mashqlari bilan shugʻullanadigan ayolda TVI 26 boʻlishi mumkin. Yogʻ foizi va bel aylanasi aniqroq: ayollarda bel 80 sm dan oshsa, xavf ortadi.',
        'Homiladorlik va emizish davrida TVI ishlatilmaydi — vazn meʼyorini shifokor belgilaydi.',
      ],
      faq: [
        { q: '40 yoshli ayol uchun qanday TVI meʼyoriy?', a: '20 yoshdagi kabi: 18,5–24,9. JSST shkalasi kattalarni yoshga boʻlmaydi.' },
        { q: '160 sm boʻyda qanday vazn meʼyoriy?', a: '47 dan 64 kg gacha — bu oraliqda TVI 18,5–24,9 boʻladi.' },
      ],
      cta: 'TVI ni hisoblash',
    },
  },
  {
    calc: 'imt', slug: 'muzhchiny',
    ru: {
      title: 'Норма ИМТ для мужчин: таблица веса по росту и возрасту | Formada',
      h1: 'Норма ИМТ для мужчин',
      desc: 'Норма ИМТ для мужчин — 18,5–24,9. Таблица нормального веса по росту от 160 до 195 см и почему у спортсменов ИМТ бывает выше.',
      answer: 'Норма ИМТ для взрослого мужчины — от 18,5 до 24,9, в любом возрасте. Для роста 178 см это вес от 59 до 79 кг.',
      tables: [
        { h2: 'Норма веса по росту для мужчин', intro: 'Вес, при котором ИМТ попадает в норму 18,5–24,9.', head: bmiHead('ru'), rows: bmiRows('ru', [160, 165, 168, 170, 173, 175, 178, 180, 183, 185, 188, 190, 195]) },
        bmiScale('ru'),
      ],
      text: [
        'У мужчин, которые качаются, ИМТ часто 26–28 при низком проценте жира: мышцы тяжёлые. Поэтому вместе с ИМТ смотрят талию: у мужчин риски растут при талии больше 94 см, а больше 102 см — высокий риск.',
        'После 65 лет многие врачи считают нормой ИМТ 22–27.',
      ],
      faq: [
        { q: 'Какой вес нормальный при росте 180 см?', a: 'От 60 до 81 кг — в этом диапазоне ИМТ 18,5–24,9.' },
        { q: 'ИМТ 27 у мужчины — это ожирение?', a: 'Нет, это лишний вес. Ожирение начинается с 30. Если вы тренируетесь и талия меньше 94 см, лишний «вес» может быть мышцами.' },
      ],
      cta: 'Посчитать свой ИМТ',
    },
    uz: {
      title: 'Erkaklar uchun TVI meʼyori: boʻyga koʻra vazn jadvali | Formada',
      h1: 'Erkaklar uchun TVI meʼyori',
      desc: 'Erkaklar uchun TVI meʼyori — 18,5–24,9. 160–195 sm boʻy uchun meʼyoriy vazn jadvali va sportchilarda TVI nega yuqori boʻladi.',
      answer: 'Katta yoshdagi erkak uchun TVI meʼyori — 18,5 dan 24,9 gacha, har qanday yoshda. 178 sm boʻy uchun bu 59–79 kg.',
      tables: [
        { h2: 'Erkaklar uchun boʻyga koʻra meʼyoriy vazn', intro: 'TVI 18,5–24,9 oraligʻiga tushadigan vazn.', head: bmiHead('uz'), rows: bmiRows('uz', [160, 165, 168, 170, 173, 175, 178, 180, 183, 185, 188, 190, 195]) },
        bmiScale('uz'),
      ],
      text: [
        'Kuch mashqlari bilan shugʻullanadigan erkaklarda TVI koʻpincha 26–28 boʻladi: mushak ogʻir. Shuning uchun bel aylanasiga ham qaraladi: erkaklarda 94 sm dan oshsa xavf ortadi, 102 sm dan oshsa — yuqori xavf.',
        '65 yoshdan keyin koʻp shifokorlar 22–27 ni meʼyor deb hisoblaydi.',
      ],
      faq: [
        { q: '180 sm boʻyda qanday vazn meʼyoriy?', a: '60 dan 81 kg gacha — bu oraliqda TVI 18,5–24,9 boʻladi.' },
        { q: 'Erkakda TVI 27 — semizlikmi?', a: 'Yoʻq, bu ortiqcha vazn. Semizlik 30 dan boshlanadi.' },
      ],
      cta: 'TVI ni hisoblash',
    },
  },
  {
    calc: 'kalorii', slug: 'skolko-nuzhno-zhenshchine',
    ru: {
      title: 'Сколько калорий нужно женщине в день: таблица по возрасту и весу | Formada',
      h1: 'Сколько калорий в день нужно женщине',
      desc: 'Женщине 30 лет весом 65 кг нужно 1 650–2 100 ккал в день в зависимости от активности. Таблицы по возрасту и весу, норма для похудения.',
      answer: 'Женщине 30 лет ростом 165 см и весом 65 кг нужно около 1 650 ккал в день при сидячей работе, 1 900 — при 1–3 тренировках в неделю и 2 100 — при 3–5. Для похудения — около 1 600 ккал.',
      tables: [
        { h2: 'Калории в день по возрасту', intro: 'Рост 165 см, вес 65 кг. Расчёт по формуле Миффлина — Сан Жеора, округлено до 50 ккал.', head: kcalHead('ru'), rows: kcalAge('ru', 65, 165, false) },
        { h2: 'Калории в день по весу', intro: 'Возраст 30 лет, рост 165 см.', head: ['Вес', ...kcalHead('ru').slice(1)], rows: kcalW('ru', [50, 55, 60, 65, 70, 75, 80, 90, 100], 165, false) },
      ],
      text: [
        '«Для похудения» — это дефицит 15% от нормы при 1–3 тренировках в неделю, как в нашем калькуляторе. Так вес уходит без голода и срывов. Опускаться ниже 1 200 ккал без врача не стоит.',
        'Цифры — ориентир. Точную норму под ваш рост, вес и цель покажет калькулятор.',
      ],
      faq: [
        { q: 'Сколько калорий нужно женщине, чтобы похудеть?', a: 'Обычно 1 400–1 600 ккал в день: это на 15–20% меньше вашей нормы. Точную цифру считает калькулятор дефицита.' },
        { q: 'Можно ли есть 1 200 ккал в день?', a: 'Недолго — да, но это нижняя граница для женщин. Меньше — риск потерять мышцы и сорваться.' },
      ],
      cta: 'Рассчитать свою норму калорий',
    },
    uz: {
      title: 'Ayolga kuniga qancha kaloriya kerak: yosh va vazn jadvali | Formada',
      h1: 'Ayolga kuniga qancha kaloriya kerak',
      desc: '30 yoshli, 65 kg vaznli ayolga faollikka qarab kuniga 1 650–2 100 kkal kerak. Yosh va vazn boʻyicha jadvallar, ozish uchun meʼyor.',
      answer: '30 yoshli, boʻyi 165 sm va vazni 65 kg boʻlgan ayolga oʻtirib ishlaganda kuniga taxminan 1 650 kkal, haftasiga 1–3 mashqda 1 900, 3–5 mashqda 2 100 kkal kerak. Ozish uchun — taxminan 1 600 kkal.',
      tables: [
        { h2: 'Yoshga koʻra kunlik kaloriya', intro: 'Boʻy 165 sm, vazn 65 kg. Miffin — San Jeor formulasi, 50 kkal gacha yaxlitlangan.', head: kcalHead('uz'), rows: kcalAge('uz', 65, 165, false) },
        { h2: 'Vaznga koʻra kunlik kaloriya', intro: 'Yosh 30, boʻy 165 sm.', head: ['Vazn', ...kcalHead('uz').slice(1)], rows: kcalW('uz', [50, 55, 60, 65, 70, 75, 80, 90, 100], 165, false) },
      ],
      text: [
        '«Ozish uchun» — haftasiga 1–3 mashqdagi meʼyordan 15% kam, kalkulyatorimizdagi kabi. Shifokorsiz 1 200 kkal dan pastga tushmang.',
        'Raqamlar — moʻljal. Aniq meʼyorni kalkulyator koʻrsatadi.',
      ],
      faq: [
        { q: 'Ozish uchun ayolga qancha kaloriya kerak?', a: 'Odatda kuniga 1 400–1 600 kkal: bu meʼyoringizdan 15–20% kam.' },
      ],
      cta: 'Kaloriya meʼyorini hisoblash',
    },
  },
  {
    calc: 'kalorii', slug: 'skolko-nuzhno-muzhchine',
    ru: {
      title: 'Сколько калорий нужно мужчине в день: таблица по возрасту и весу | Formada',
      h1: 'Сколько калорий в день нужно мужчине',
      desc: 'Мужчине 30 лет весом 80 кг нужно 2 100–2 750 ккал в день в зависимости от активности. Таблицы по возрасту и весу, норма для похудения и набора.',
      answer: 'Мужчине 30 лет ростом 178 см и весом 80 кг нужно около 2 100 ккал в день при сидячей работе, 2 450 — при 1–3 тренировках в неделю и 2 750 — при 3–5. Для похудения — около 2 050 ккал.',
      tables: [
        { h2: 'Калории в день по возрасту', intro: 'Рост 178 см, вес 80 кг. Расчёт по формуле Миффлина — Сан Жеора, округлено до 50 ккал.', head: kcalHead('ru'), rows: kcalAge('ru', 80, 178, true) },
        { h2: 'Калории в день по весу', intro: 'Возраст 30 лет, рост 178 см.', head: ['Вес', ...kcalHead('ru').slice(1)], rows: kcalW('ru', [60, 65, 70, 75, 80, 85, 90, 100, 110, 120], 178, true) },
      ],
      text: [
        'Для набора массы к норме при вашей активности добавляют 10–15% и 1,6–2 г белка на кг веса. Для похудения — минус 15%.',
        'Ниже 1 500 ккал мужчине без врача опускаться не стоит.',
      ],
      faq: [
        { q: 'Сколько калорий нужно мужчине, чтобы похудеть?', a: 'Обычно 1 800–2 200 ккал в день — на 15–20% меньше вашей нормы.' },
        { q: 'Сколько калорий нужно для набора мышц?', a: 'На 10–15% больше нормы, то есть 3 000–3 150 ккал для мужчины 80 кг с 3–5 тренировками.' },
      ],
      cta: 'Рассчитать свою норму калорий',
    },
    uz: {
      title: 'Erkakka kuniga qancha kaloriya kerak: yosh va vazn jadvali | Formada',
      h1: 'Erkakka kuniga qancha kaloriya kerak',
      desc: '30 yoshli, 80 kg vaznli erkakka faollikka qarab kuniga 2 100–2 750 kkal kerak. Yosh va vazn boʻyicha jadvallar.',
      answer: '30 yoshli, boʻyi 178 sm va vazni 80 kg boʻlgan erkakka oʻtirib ishlaganda kuniga taxminan 2 100 kkal, haftasiga 1–3 mashqda 2 450, 3–5 mashqda 2 750 kkal kerak. Ozish uchun — taxminan 2 050 kkal.',
      tables: [
        { h2: 'Yoshga koʻra kunlik kaloriya', intro: 'Boʻy 178 sm, vazn 80 kg. Miffin — San Jeor formulasi, 50 kkal gacha yaxlitlangan.', head: kcalHead('uz'), rows: kcalAge('uz', 80, 178, true) },
        { h2: 'Vaznga koʻra kunlik kaloriya', intro: 'Yosh 30, boʻy 178 sm.', head: ['Vazn', ...kcalHead('uz').slice(1)], rows: kcalW('uz', [60, 65, 70, 75, 80, 85, 90, 100, 110, 120], 178, true) },
      ],
      text: [
        'Mushak yigʻish uchun meʼyorga 10–15% qoʻshiladi va vaznning har kg iga 1,6–2 g oqsil. Ozish uchun — 15% kam.',
      ],
      faq: [
        { q: 'Ozish uchun erkakka qancha kaloriya kerak?', a: 'Odatda kuniga 1 800–2 200 kkal — meʼyordan 15–20% kam.' },
      ],
      cta: 'Kaloriya meʼyorini hisoblash',
    },
  },
  {
    calc: 'pulsovye-zony', slug: 'norma-v-pokoe',
    ru: {
      title: 'Нормальный пульс в покое: таблица по возрасту для взрослых и детей | Formada',
      h1: 'Нормальный пульс в покое по возрасту',
      desc: 'Норма пульса в покое у взрослых — 60–100 ударов в минуту, у спортсменов 40–60. Таблица нормы пульса по возрасту для детей и взрослых, когда идти к врачу.',
      answer: 'Нормальный пульс в покое у взрослого — от 60 до 100 ударов в минуту. У тренированных людей он бывает 40–60. У детей пульс выше: у малышей 1–2 лет — 80–130.',
      tables: [
        { h2: 'Норма пульса в покое по возрасту', intro: 'Удары в минуту в состоянии покоя. Данные Национальной медицинской библиотеки США (MedlinePlus).', head: ['Возраст', 'Норма, уд/мин'], rows: [['Новорождённые до 1 месяца', '70–190'], ['1–11 месяцев', '80–160'], ['1–2 года', '80–130'], ['3–4 года', '80–120'], ['5–6 лет', '75–115'], ['7–9 лет', '70–110'], ['10 лет и взрослые', '60–100'], ['Тренированные спортсмены', '40–60']] },
      ],
      text: [
        'Как мерить: утром, сидя или лёжа, после 5 минут покоя. Нащупайте пульс на запястье или шее и считайте 30 секунд, умножьте на 2. Часы и браслеты дают близкую цифру.',
        'Пульс в покое падает, когда растёт выносливость: после пары месяцев регулярного кардио он часто снижается на 5–10 ударов.',
        'К врачу — если пульс в покое постоянно выше 100 или ниже 50 без тренировок, и особенно если есть головокружение, одышка или обмороки.',
      ],
      faq: [
        { q: 'Пульс 90 в покое — это нормально?', a: 'Да, это в пределах нормы 60–100. Но если раньше было 70, а стало 90, стоит поспать, проверить стресс, кофе и при необходимости сходить к терапевту.' },
        { q: 'Какой пульс нужен для сжигания жира?', a: 'Около 60–70% от максимума. Для 30 лет это примерно 110–130 ударов в минуту — точную зону покажет калькулятор.' },
      ],
      cta: 'Посчитать пульсовые зоны',
    },
    uz: {
      title: 'Tinch holatdagi normal puls: yoshga koʻra jadval | Formada',
      h1: 'Yoshga koʻra tinch holatdagi normal puls',
      desc: 'Kattalarda tinch holatdagi puls meʼyori — daqiqasiga 60–100 zarba, sportchilarda 40–60. Bolalar va kattalar uchun jadval.',
      answer: 'Kattalarda tinch holatdagi normal puls — daqiqasiga 60 dan 100 gacha zarba. Mashq qiladigan odamlarda 40–60 boʻladi. Bolalarda puls yuqoriroq: 1–2 yoshda — 80–130.',
      tables: [
        { h2: 'Yoshga koʻra tinch holatdagi puls meʼyori', intro: 'Daqiqasiga zarba. AQSh Milliy tibbiyot kutubxonasi (MedlinePlus) maʼlumotlari.', head: ['Yosh', 'Meʼyor, zarba/daq'], rows: [['Chaqaloqlar (1 oygacha)', '70–190'], ['1–11 oy', '80–160'], ['1–2 yosh', '80–130'], ['3–4 yosh', '80–120'], ['5–6 yosh', '75–115'], ['7–9 yosh', '70–110'], ['10 yosh va kattalar', '60–100'], ['Mashq qilgan sportchilar', '40–60']] },
      ],
      text: [
        'Qanday oʻlchash kerak: ertalab, 5 daqiqa tinch oʻtirgandan keyin. Bilak yoki boʻyindan 30 soniya sanang va 2 ga koʻpaytiring.',
        'Shifokorga — agar puls doimo 100 dan yuqori yoki mashqsiz 50 dan past boʻlsa, ayniqsa bosh aylanishi yoki hansirash boʻlsa.',
      ],
      faq: [
        { q: 'Tinch holatda puls 90 — normalmi?', a: 'Ha, bu 60–100 meʼyori ichida.' },
      ],
      cta: 'Puls zonalarini hisoblash',
    },
  },
  {
    calc: 'shagi-v-kalorii', slug: 'skolko-shagov-v-den',
    ru: {
      title: 'Сколько шагов в день нужно проходить: норма по возрасту и для похудения | Formada',
      h1: 'Сколько шагов в день нужно проходить',
      desc: 'Норма шагов в день: 7 000–10 000 для взрослых до 60 лет, 6 000–8 000 после 60. Откуда взялись 10 000 шагов и сколько калорий они сжигают.',
      answer: 'Взрослым до 60 лет полезно проходить 7 000–10 000 шагов в день, после 60 лет — 6 000–8 000. Уже 7 000 шагов дают большую часть пользы для здоровья: по крупным исследованиям риск ранней смерти у таких людей заметно ниже, чем у тех, кто делает 2 000.',
      tables: [
        { h2: 'Норма шагов по возрасту', head: ['Возраст', 'Шагов в день', 'Это примерно'], rows: [['18–59 лет', '7 000–10 000', '5–7 км, 70–100 минут'], ['60 лет и старше', '6 000–8 000', '4–5,5 км, 60–80 минут'], ['Для похудения', 'от 10 000', 'вместе с дефицитом калорий']] },
        { h2: 'Сколько калорий сжигают шаги', intro: 'Для роста 170 см и веса 70 кг, темп около 100 шагов в минуту.', head: ['Шагов', 'Километров', 'Минут', 'Калорий'], rows: [3000, 5000, 7000, 10000, 12000, 15000].map((st) => { const k = (st * 170 * 0.415) / 100000; return [fx(st), fx(k, 1), fx(st / 100), `${fx(k * 70 * 0.5)} ккал`]; }) },
      ],
      text: [
        'Цифра 10 000 появилась в 1965 году в Японии: так назывался шагомер «Манпо-кэй» — «счётчик 10 000 шагов». Это была реклама, а не медицинская норма. Исследования последних лет показывают, что польза растёт примерно до 8–10 тысяч шагов у людей до 60 лет и до 6–8 тысяч у старших.',
        'Темп тоже важен: быстрая ходьба, когда трудно петь, но можно говорить, полезнее медленной прогулки с теми же шагами.',
      ],
      faq: [
        { q: 'Сколько шагов в день нужно, чтобы похудеть?', a: 'Шаги помогают, но худеют от дефицита калорий. 10 000 шагов сжигают около 250 ккал у человека 70 кг — это примерно одна булочка.' },
        { q: '10 000 шагов — это сколько километров?', a: 'Около 7 км при росте 170 см. Чем выше рост, тем длиннее шаг.' },
      ],
      cta: 'Посчитать калории в шагах',
    },
    uz: {
      title: 'Kuniga necha qadam yurish kerak: yosh boʻyicha meʼyor | Formada',
      h1: 'Kuniga necha qadam yurish kerak',
      desc: 'Kunlik qadam meʼyori: 60 yoshgacha 7 000–10 000, 60 yoshdan keyin 6 000–8 000. 10 000 qadam qayerdan chiqqan va qancha kaloriya yoqadi.',
      answer: '60 yoshgacha boʻlgan kattalarga kuniga 7 000–10 000 qadam, 60 yoshdan keyin 6 000–8 000 qadam foydali. 7 000 qadamning oʻzi sogʻliq uchun foydaning katta qismini beradi.',
      tables: [
        { h2: 'Yoshga koʻra qadam meʼyori', head: ['Yosh', 'Kuniga qadam', 'Bu taxminan'], rows: [['18–59 yosh', '7 000–10 000', '5–7 km, 70–100 daqiqa'], ['60 yosh va katta', '6 000–8 000', '4–5,5 km, 60–80 daqiqa'], ['Ozish uchun', '10 000 dan', 'kaloriya kamomadi bilan birga']] },
        { h2: 'Qadamlar qancha kaloriya yoqadi', intro: 'Boʻy 170 sm, vazn 70 kg, daqiqasiga taxminan 100 qadam.', head: ['Qadam', 'Kilometr', 'Daqiqa', 'Kaloriya'], rows: [3000, 5000, 7000, 10000, 12000, 15000].map((st) => { const k = (st * 170 * 0.415) / 100000; return [fx(st), fx(k, 1), fx(st / 100), `${fx(k * 70 * 0.5)} kkal`]; }) },
      ],
      text: [
        '10 000 raqami 1965 yilda Yaponiyada qadam oʻlchagich reklamasidan chiqqan, tibbiy meʼyor emas. Soʻnggi tadqiqotlarga koʻra foyda 60 yoshgacha taxminan 8–10 ming, kattalarda 6–8 ming qadamgacha oshadi.',
      ],
      faq: [
        { q: '10 000 qadam necha kilometr?', a: '170 sm boʻyda taxminan 7 km.' },
      ],
      cta: 'Qadamdagi kaloriyani hisoblash',
    },
  },
  {
    calc: 'idealnyy-ves', slug: 'zhenshchiny',
    ru: {
      title: 'Идеальный вес для женщин по росту и возрасту: таблица | Formada',
      h1: 'Идеальный вес для женщины по росту и возрасту',
      desc: 'Таблица идеального веса для женщин ростом 150–180 см: по формулам Девайна, Робинсона и Миллера, здоровый диапазон по ИМТ и норма после 65 лет.',
      answer: 'Идеальный вес женщины ростом 165 см по медицинским формулам — 57–60 кг, а здоровый диапазон — от 50 до 68 кг. Возраст в формулах не учитывается; после 65 лет врачи советуют держаться в верхней части нормы.',
      tables: [{ h2: 'Идеальный вес для женщин: таблица по росту', intro: 'Формулы Девайна, Робинсона и Миллера дают разные цифры — показываем разброс между ними.', head: idealHead('ru'), rows: idealRows('ru', FW, false) }],
      text: [
        'Почему формул несколько: их придумали в 1970–80-х для расчёта доз лекарств, а не для похудения. Поэтому «идеальный вес» — это ориентир, а здоровым считается весь диапазон по ИМТ.',
        'Возраст. До 65 лет норма одна. После 65 лет небольшой запас веса защищает при болезнях и переломах, поэтому многие врачи считают нормой ИМТ 22–27 — это последний столбец таблицы.',
        'Если вы тренируетесь, вес может быть выше таблицы при подтянутой фигуре. Точнее смотреть процент жира и талию: у женщин риски растут при талии больше 80 см.',
      ],
      faq: [
        { q: 'Какой идеальный вес при росте 160 см?', a: 'По формулам — 52–57 кг, здоровый диапазон — 47–64 кг.' },
        { q: 'Какой идеальный вес при росте 170 см?', a: 'По формулам — 61–63 кг, здоровый диапазон — 53–72 кг.' },
      ],
      cta: 'Рассчитать идеальный вес',
    },
    uz: {
      title: 'Ayollar uchun ideal vazn: boʻy va yosh boʻyicha jadval | Formada',
      h1: 'Ayol uchun boʻy va yoshga koʻra ideal vazn',
      desc: '150–180 sm boʻyli ayollar uchun ideal vazn jadvali: Devayn, Robinson va Miller formulalari, TVI boʻyicha sogʻlom oraliq va 65 yoshdan keyingi meʼyor.',
      answer: '165 sm boʻyli ayolning tibbiy formulalar boʻyicha ideal vazni — 57–60 kg, sogʻlom oraliq esa 50 dan 68 kg gacha. Formulalarda yosh hisobga olinmaydi.',
      tables: [{ h2: 'Ayollar uchun ideal vazn: boʻy boʻyicha jadval', intro: 'Devayn, Robinson va Miller formulalari turli raqam beradi — oraliqni koʻrsatamiz.', head: idealHead('uz'), rows: idealRows('uz', FW, false) }],
      text: [
        'Formulalar 1970–80-yillarda dori dozasini hisoblash uchun yaratilgan. Shuning uchun «ideal vazn» — moʻljal, sogʻlom deb TVI boʻyicha butun oraliq hisoblanadi.',
        '65 yoshdan keyin koʻp shifokorlar TVI 22–27 ni meʼyor deb hisoblaydi — jadvalning oxirgi ustuni.',
      ],
      faq: [{ q: '160 sm boʻyda ideal vazn qancha?', a: 'Formulalar boʻyicha 52–57 kg, sogʻlom oraliq — 47–64 kg.' }],
      cta: 'Ideal vaznni hisoblash',
    },
  },
  {
    calc: 'idealnyy-ves', slug: 'muzhchiny',
    ru: {
      title: 'Идеальный вес для мужчин по росту и возрасту: таблица | Formada',
      h1: 'Идеальный вес для мужчины по росту и возрасту',
      desc: 'Таблица идеального веса для мужчин ростом 160–195 см: по формулам Девайна, Робинсона и Миллера, здоровый диапазон по ИМТ и норма после 65 лет.',
      answer: 'Идеальный вес мужчины ростом 178 см по медицинским формулам — 70–73 кг, здоровый диапазон — от 59 до 79 кг. Возраст в формулах не учитывается.',
      tables: [{ h2: 'Идеальный вес для мужчин: таблица по росту', intro: 'Разброс между формулами Девайна, Робинсона и Миллера.', head: idealHead('ru'), rows: idealRows('ru', MW, true) }],
      text: [
        'Формулы не видят мышц. У мужчины, который регулярно тренируется, вес на 5–10 кг выше таблицы может быть нормой. Проверка простая: талия меньше 94 см — повода для тревоги обычно нет.',
        'После 65 лет многие врачи считают нормой ИМТ 22–27 — это последний столбец таблицы.',
      ],
      faq: [
        { q: 'Какой идеальный вес при росте 175 см?', a: 'По формулам — 69–70 кг, здоровый диапазон — 57–76 кг.' },
        { q: 'Какой идеальный вес при росте 180 см?', a: 'По формулам — 72–75 кг, здоровый диапазон — 60–81 кг.' },
      ],
      cta: 'Рассчитать идеальный вес',
    },
    uz: {
      title: 'Erkaklar uchun ideal vazn: boʻy va yosh boʻyicha jadval | Formada',
      h1: 'Erkak uchun boʻy va yoshga koʻra ideal vazn',
      desc: '160–195 sm boʻyli erkaklar uchun ideal vazn jadvali: Devayn, Robinson va Miller formulalari, TVI boʻyicha sogʻlom oraliq.',
      answer: '178 sm boʻyli erkakning formulalar boʻyicha ideal vazni — 70–73 kg, sogʻlom oraliq — 59 dan 79 kg gacha.',
      tables: [{ h2: 'Erkaklar uchun ideal vazn: boʻy boʻyicha jadval', intro: 'Devayn, Robinson va Miller formulalari oraligʻi.', head: idealHead('uz'), rows: idealRows('uz', MW, true) }],
      text: ['Formulalar mushakni koʻrmaydi. Muntazam mashq qiladigan erkakda jadvaldan 5–10 kg ortiq vazn meʼyor boʻlishi mumkin. Bel aylanasi 94 sm dan kam boʻlsa, xavotirga odatda sabab yoʻq.'],
      faq: [{ q: '180 sm boʻyda ideal vazn qancha?', a: 'Formulalar boʻyicha 72–75 kg, sogʻlom oraliq — 60–81 kg.' }],
      cta: 'Ideal vaznni hisoblash',
    },
  },
  {
    calc: 'deficit-kalorii', slug: 'skolko-est-chtoby-pohudet',
    ru: {
      title: 'Сколько калорий есть, чтобы похудеть: таблица дефицита | Formada',
      h1: 'Сколько калорий в день есть, чтобы похудеть',
      desc: 'Чтобы похудеть, ешьте на 15–20% меньше своей нормы. Таблица: норма калорий → сколько есть для похудения → сколько кг уйдёт в неделю.',
      answer: 'Чтобы похудеть, ешьте на 15–20% меньше своей нормы калорий. Если ваша норма 2 000 ккал, для похудения — 1 600–1 700 ккал в день, и вес будет уходить примерно на 0,3–0,35 кг в неделю.',
      tables: [{ h2: 'Сколько есть для похудения: таблица', intro: '1 кг жира — около 7 700 ккал. Скорость похудения посчитана по этой цифре; в первые недели вес уходит быстрее за счёт воды.', head: ['Ваша норма', 'Дефицит 15%', 'Дефицит 20%', 'Минус в неделю'], rows: defRows('ru') }],
      text: [
        'Сначала узнайте свою норму — сколько вы тратите в день. Это зависит от пола, возраста, роста, веса и активности; калькулятор посчитает за минуту.',
        'Не опускайтесь ниже 1 200 ккал для женщин и 1 500 ккал для мужчин без врача. Жёсткий дефицит съедает мышцы и почти всегда заканчивается срывом.',
        'Чтобы уходил жир, а не мышцы: 1,6–2 г белка на кг веса и 2–3 силовые тренировки в неделю.',
      ],
      faq: [
        { q: 'Можно ли худеть на 1 500 ккал в день?', a: 'Женщине с нормой 1 800–2 000 ккал — да, это дефицит 15–25%. Мужчине это часто слишком мало.' },
        { q: 'Почему вес стоит на дефиците?', a: 'Чаще всего калории считаются неточно: масло, соусы, перекусы. Второе — задержка воды после тренировок. Смотрите на тренд за 2–3 недели, а не на день.' },
      ],
      cta: 'Рассчитать дефицит калорий',
    },
    uz: {
      title: 'Ozish uchun qancha kaloriya yeyish kerak: kamomad jadvali | Formada',
      h1: 'Ozish uchun kuniga qancha kaloriya yeyish kerak',
      desc: 'Ozish uchun meʼyoringizdan 15–20% kam yeng. Jadval: kaloriya meʼyori → ozish uchun qancha → haftasiga necha kg ketadi.',
      answer: 'Ozish uchun kaloriya meʼyoringizdan 15–20% kam yeng. Meʼyoringiz 2 000 kkal boʻlsa, ozish uchun kuniga 1 600–1 700 kkal, vazn haftasiga taxminan 0,3–0,35 kg ketadi.',
      tables: [{ h2: 'Ozish uchun qancha yeyish kerak: jadval', intro: '1 kg yogʻ — taxminan 7 700 kkal. Dastlabki haftalarda suv hisobiga vazn tezroq ketadi.', head: ['Meʼyoringiz', '15% kamomad', '20% kamomad', 'Haftasiga kamayish'], rows: defRows('uz') }],
      text: [
        'Avval meʼyoringizni bilib oling — kuniga qancha sarflaysiz. Kalkulyator bir daqiqada hisoblaydi.',
        'Shifokorsiz ayollar 1 200, erkaklar 1 500 kkal dan pastga tushmang.',
      ],
      faq: [{ q: 'Kuniga 1 500 kkal bilan ozsa boʻladimi?', a: 'Meʼyori 1 800–2 000 kkal boʻlgan ayolga — ha. Erkakka bu koʻpincha juda kam.' }],
      cta: 'Kaloriya kamomadini hisoblash',
    },
  },
];

export const questionsOf = (calc: string) => QUESTIONS.filter((q) => q.calc === calc);
