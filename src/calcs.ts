/** Калькуляторы Formada: описание полей и тексты на двух языках. Формулы — в [calc].astro (общий скрипт по kind). */
import type { Lang } from './i18n';

type Field =
  | { id: string; kind: 'num'; min: number; max: number; value: number; step?: number; label: Record<Lang, string> }
  | { id: string; kind: 'sel'; value: string; label: Record<Lang, string>; options: { v: string; t: Record<Lang, string> }[] };

export interface Calc {
  slug: string;
  icon: string;
  fields: Field[];
  /** подписи трёх карточек результата */
  out: Record<Lang, [string, string, string]>;
  ru: { name: string; title: string; desc: string; h1: string; lead: string; how: string; howText: string; faq: { q: string; a: string }[] };
  uz: { name: string; title: string; desc: string; h1: string; lead: string; how: string; howText: string; faq: { q: string; a: string }[] };
  cta: Record<Lang, string>;
}

const sex: Field = { id: 'sex', kind: 'sel', value: 'w', label: { ru: 'Пол', uz: 'Jinsi' }, options: [{ v: 'w', t: { ru: 'Женщина', uz: 'Ayol' } }, { v: 'm', t: { ru: 'Мужчина', uz: 'Erkak' } }] };
const height: Field = { id: 'height', kind: 'num', min: 120, max: 230, value: 165, label: { ru: 'Рост, см', uz: 'Boʻy, sm' } };
const weight: Field = { id: 'weight', kind: 'num', min: 35, max: 250, value: 70, step: 0.1, label: { ru: 'Вес, кг', uz: 'Vazn, kg' } };
const goal: Field = {
  id: 'goal', kind: 'sel', value: 'lose', label: { ru: 'Цель', uz: 'Maqsad' },
  options: [
    { v: 'lose', t: { ru: 'Похудеть', uz: 'Ozish' } },
    { v: 'keep', t: { ru: 'Держать вес', uz: 'Vaznni saqlash' } },
    { v: 'gain', t: { ru: 'Набрать мышцы', uz: 'Mushak yigʻish' } },
  ],
};

export const CALCS: Calc[] = [
  {
    slug: 'imt', icon: 'scale',
    fields: [sex, height, weight],
    out: { ru: ['Ваш ИМТ', 'Что это значит', 'Нормальный вес'], uz: ['Sizning TVI', 'Bu nimani anglatadi', 'Meʼyoriy vazn'] },
    ru: {
      name: 'Калькулятор ИМТ',
      title: 'Калькулятор ИМТ онлайн: индекс массы тела, таблица ВОЗ',
      desc: 'ИМТ = вес ÷ рост². Норма по ВОЗ — 18,5–24,9. Введите рост и вес: калькулятор посчитает индекс массы тела и норму веса для роста 150–195 см.',
      h1: 'Калькулятор ИМТ: индекс массы тела',
      lead: 'Введите рост и вес. Калькулятор покажет индекс массы тела, что он значит и в каком диапазоне вес считается нормальным для вашего роста.',
      how: 'Как считается ИМТ',
      howText: 'ИМТ — это вес в килограммах, делённый на рост в метрах в квадрате. Например, 70 кг при росте 165 см: 70 ÷ (1,65 × 1,65) = 25,7. По шкале ВОЗ: меньше 18,5 — недостаток веса, 18,5–24,9 — норма, 25–29,9 — лишний вес, 30 и больше — ожирение. ИМТ не видит мышцы: у спортсмена с большой мышечной массой он бывает завышен. Для точной картины посмотрите ещё процент жира.',
      faq: [
        { q: 'Какой ИМТ считается нормальным?', a: 'По шкале ВОЗ норма — от 18,5 до 24,9 для взрослых мужчин и женщин.' },
        { q: 'Подходит ли ИМТ спортсменам?', a: 'Не всегда. ИМТ не отличает мышцы от жира, поэтому у людей с большой мышечной массой он показывает лишний вес, которого нет. Таким людям лучше смотреть процент жира.' },
        { q: 'Как рассчитать ИМТ онлайн по росту и весу?', a: 'Введите рост и вес в калькулятор выше — результат появится сразу. Вручную: вес в кг делим на рост в метрах в квадрате.' },
        { q: 'Один ли ИМТ для мужчин и женщин?', a: 'Формула и шкала ВОЗ одинаковы для взрослых мужчин и женщин. У женщин при том же ИМТ обычно выше процент жира.' },
        { q: 'Можно ли считать ИМТ детям?', a: 'Нет, для детей и подростков используют отдельные таблицы по возрасту. Этот калькулятор — для взрослых.' },
        { q: 'ИМТ 25 — это много?', a: 'Это граница: с 25 ВОЗ считает вес лишним, но ещё не ожирением. Например, при росте 170 см ИМТ 25 — это 72 кг, а норма для этого роста — 53–72 кг.' },
        { q: 'Есть ли другая норма ИМТ для азиатов?', a: 'Эксперты ВОЗ в 2004 году (журнал The Lancet) отметили, что у жителей Азии риск диабета и болезней сердца растёт при меньшем ИМТ, и предложили дополнительные пороги 23 и 27,5. Официальная шкала при этом не менялась: норма — 18,5–24,9.' },
        { q: 'Что делать, если ИМТ выше 30?', a: 'ИМТ 30 и выше ВОЗ относит к ожирению. Это повод сходить к терапевту и проверить давление, сахар и холестерин. Калькулятор не заменяет врача.' },
      ],
    },
    uz: {
      name: 'TVI kalkulyatori',
      title: 'TVI hisoblash: tana vazni indeksi kalkulyatori (TMI)',
      desc: 'TVI = vazn ÷ boʻy². JSST meʼyori — 18,5–24,9. Boʻy va vaznni kiriting: kalkulyator tana vazni indeksini (TMI) va boʻyingiz uchun meʼyoriy vaznni hisoblaydi.',
      h1: 'TVI hisoblash: tana vazni indeksi kalkulyatori',
      lead: 'Boʻy va vazningizni kiriting. Kalkulyator tana vazni indeksini, uning maʼnosini va boʻyingiz uchun meʼyoriy vazn oraligʻini koʻrsatadi.',
      how: 'TVI qanday hisoblanadi',
      howText: 'TVI — kilogrammdagi vaznni metrdagi boʻyning kvadratiga boʻlish. Masalan, 165 sm boʻyda 70 kg: 70 ÷ (1,65 × 1,65) = 25,7. JSST shkalasi boʻyicha: 18,5 dan kam — vazn yetishmasligi, 18,5–24,9 — meʼyor, 25–29,9 — ortiqcha vazn, 30 va undan yuqori — semizlik. TVI mushaklarni koʻrmaydi: mushagi koʻp sportchida u yuqori chiqishi mumkin. Aniqroq bilish uchun yogʻ foizini ham koʻring.',
      faq: [
        { q: 'Qanday TVI meʼyoriy hisoblanadi?', a: 'JSST shkalasi boʻyicha kattalar uchun meʼyor 18,5 dan 24,9 gacha.' },
        { q: 'TVI sportchilarga toʻgʻri keladimi?', a: 'Har doim emas. TVI mushakni yogʻdan ajratmaydi, shuning uchun mushagi koʻp odamlarda yoʻq ortiqcha vaznni koʻrsatadi. Ularga yogʻ foizini koʻrish yaxshiroq.' },
        { q: 'TVI ni boʻy va vazn boʻyicha onlayn qanday hisoblayman?', a: 'Yuqoridagi kalkulyatorga boʻy va vaznni kiriting — natija darhol chiqadi. Qoʻlda: kilogrammdagi vaznni metrdagi boʻyning kvadratiga boʻling.' },
        { q: 'Erkak va ayol uchun TVI bir xilmi?', a: 'Formula va JSST shkalasi kattalar erkak va ayollar uchun bir xil. Ayollarda bir xil TVI da odatda yogʻ foizi yuqoriroq.' },
        { q: 'TVI, TMI va vazn-boʻy indeksi — bir narsami?', a: 'Ha. Tana vazni indeksi (TVI), tana massasi indeksi (TMI) va vazn-boʻy indeksi — bitta koʻrsatkichning turli nomlari, ruschada ИМТ, inglizchada BMI. Formulasi bir xil: vazn (kg) ÷ boʻy (m)².' },
        { q: 'Bolalar uchun TVI hisoblasa boʻladimi?', a: 'Yoʻq, bolalar va oʻsmirlar uchun yoshga qarab alohida jadvallar ishlatiladi. Bu kalkulyator kattalar uchun.' },
        { q: 'TVI 25 — bu koʻpmi?', a: 'Bu chegara: JSST 25 dan boshlab vaznni ortiqcha deb hisoblaydi, lekin hali semizlik emas. Masalan, 170 sm boʻyda TVI 25 — bu 72 kg, shu boʻy uchun meʼyor esa 53–72 kg.' },
        { q: 'Osiyoliklar uchun TVI meʼyori boshqachami?', a: 'JSST ekspertlari 2004 yilda (The Lancet jurnali) Osiyo aholisida diabet va yurak kasalliklari xavfi pastroq TVI da oshishini qayd etib, qoʻshimcha 23 va 27,5 chegaralarini taklif qilgan. Rasmiy shkala oʻzgarmagan: meʼyor 18,5–24,9.' },
        { q: 'TVI 30 dan yuqori boʻlsa nima qilish kerak?', a: 'JSST TVI 30 va undan yuqorini semizlik deb hisoblaydi. Bu terapevtga borib, qon bosimi, qand va xolesterinni tekshirish uchun sabab. Kalkulyator shifokor oʻrnini bosmaydi.' },
      ],
    },
    cta: { ru: 'Хотите прийти к норме? Тренер Formada посчитает калории и будет вести вас каждый день', uz: 'Meʼyorga kelmoqchimisiz? Formada murabbiyi kaloriyani hisoblaydi va har kuni yoʻl koʻrsatadi' },
  },
  {
    slug: 'bzhu', icon: 'chart-pie',
    fields: [weight, { id: 'kcal', kind: 'num', min: 1000, max: 5000, value: 1800, step: 10, label: { ru: 'Калорий в день', uz: 'Kuniga kaloriya' } }, goal],
    out: { ru: ['Белки', 'Жиры', 'Углеводы'], uz: ['Oqsil', 'Yogʻ', 'Uglevod'] },
    ru: {
      name: 'Калькулятор БЖУ',
      title: 'Калькулятор БЖУ онлайн: расчёт белков, жиров и углеводов',
      desc: 'Расчёт БЖУ по весу и калориям: при 70 кг и 1800 ккал — 126 г белка, 56 г жиров, 198 г углеводов. Таблицы на кг веса, проценты, формула.',
      h1: 'Калькулятор БЖУ: сколько белков, жиров и углеводов в день',
      lead: 'БЖУ считают от веса: белка 1,6–1,8 г на килограмм, жиров не меньше 0,8 г на килограмм (около 25% калорий), а углеводы закрывают остаток. Например, при весе 70 кг и 1800 ккал в день выходит 126 г белка, 56 г жиров и 198 г углеводов. Введите свои цифры, и калькулятор разложит калории на граммы. Норму калорий можно узнать в соседнем калькуляторе.',
      how: 'Как считаем',
      howText: 'Белок — от веса тела: 1,8 г на кг при похудении и наборе мышц, 1,6 г при поддержании. Жиры — 25% калорий, но не меньше 0,8 г на кг: ниже опускаться вредно для гормонов. Углеводы — всё, что осталось. В 1 г белка и углеводов 4 ккал, в 1 г жира — 9 ккал.',
      faq: [
        { q: 'Какое БЖУ нужно для похудения?', a: 'Главное при похудении — дефицит калорий и достаточно белка: около 1,6–2 г на килограмм веса. Жиров — не меньше 0,8 г на кг, остальное углеводы.' },
        { q: 'Сколько белка в день нужно девушке?', a: 'При тренировках — примерно 1,6–1,8 г на килограмм веса. Девушке весом 60 кг это около 100 г белка в день.' },
        { q: 'Можно ли убрать углеводы совсем?', a: 'Не нужно. Углеводы дают энергию для тренировок. Худеют от общего дефицита калорий, а не от отказа от углеводов.' },
        { q: 'Как рассчитать БЖУ на кг веса?', a: 'Белок: вес × 1,6–1,8 г. Жиры: вес × 0,8–1 г. Углеводы: (калории − белок × 4 − жиры × 9) ÷ 4. Для 70 кг и 1800 ккал: 126 г белка, 56 г жиров, 198 г углеводов.' },
        { q: 'Как посчитать калории из БЖУ?', a: 'Калории = белки × 4 + жиры × 9 + углеводы × 4. Например, 100 г белка, 60 г жиров и 200 г углеводов дают 400 + 540 + 800 = 1740 ккал.' },
        { q: 'Какие пропорции БЖУ в процентах правильные?', a: 'Одной пропорции на всех нет, проценты меняются вместе с калориями. Надёжнее считать белок и жиры от веса, а углеводы остатком. ВОЗ советует, чтобы жиры давали не больше 30% калорий, а свободный сахар меньше 10%. При весе 70 кг и 1800 ккал выходит примерно 28% белков, 28% жиров и 44% углеводов.' },
      ],
    },
    uz: {
      name: 'OYU kalkulyatori',
      title: 'OYU kalkulyatori onlayn: oqsil, yogʻ va uglevodni hisoblash',
      desc: 'Vazn va kaloriya boʻyicha OYU hisobi: 70 kg va 1800 kkal da — 126 g oqsil, 56 g yogʻ, 198 g uglevod. Har kg vazn uchun jadvallar, foizlar, formula.',
      h1: 'OYU kalkulyatori: kuniga qancha oqsil, yogʻ va uglevod',
      lead: 'OYU vazndan hisoblanadi: har kilogrammga 1,6–1,8 g oqsil, kamida 0,8 g yogʻ (kaloriyaning taxminan 25%), uglevod esa qolgan kaloriyani toʻldiradi. Masalan, 70 kg vazn va kuniga 1800 kkal da 126 g oqsil, 56 g yogʻ va 198 g uglevod. Oʻz raqamlaringizni kiriting, kalkulyator kaloriyani grammlarga taqsimlaydi. Kaloriya meʼyorini yonidagi kalkulyatorda bilib olasiz.',
      how: 'Qanday hisoblaymiz',
      howText: 'Oqsil — tana vaznidan: ozish va mushak yigʻishda har kg ga 1,8 g, saqlashda 1,6 g. Yogʻ — kaloriyaning 25%, lekin har kg ga 0,8 g dan kam emas: undan pastga tushish gormonlar uchun zararli. Uglevod — qolgan hammasi. 1 g oqsil va uglevodda 4 kkal, 1 g yogʻda 9 kkal.',
      faq: [
        { q: 'Ozish uchun qanday OYU kerak?', a: 'Ozishda asosiysi — kaloriya kamomadi va yetarli oqsil: har kilogramm vaznga taxminan 1,6–2 g. Yogʻ — har kg ga kamida 0,8 g, qolgani uglevod.' },
        { q: 'Qizga kuniga qancha oqsil kerak?', a: 'Mashgʻulot qilsa — har kilogramm vaznga taxminan 1,6–1,8 g. 60 kg vazndagi qizga bu kuniga 100 g ga yaqin oqsil.' },
        { q: 'Uglevodni butunlay olib tashlasa boʻladimi?', a: 'Kerak emas. Uglevod mashgʻulot uchun energiya beradi. Umumiy kaloriya kamomadidan ozishadi, uglevoddan voz kechishdan emas.' },
        { q: 'Har kg vazn uchun OYU qanday hisoblanadi?', a: 'Oqsil: vazn × 1,6–1,8 g. Yogʻ: vazn × 0,8–1 g. Uglevod: (kaloriya − oqsil × 4 − yogʻ × 9) ÷ 4. 70 kg va 1800 kkal uchun: 126 g oqsil, 56 g yogʻ, 198 g uglevod.' },
        { q: 'OYU dan kaloriyani qanday hisoblash mumkin?', a: 'Kaloriya = oqsil × 4 + yogʻ × 9 + uglevod × 4. Masalan, 100 g oqsil, 60 g yogʻ va 200 g uglevod 400 + 540 + 800 = 1740 kkal beradi.' },
        { q: 'OYU ning toʻgʻri foiz nisbati qanday?', a: 'Hammaga bir xil nisbat yoʻq, foizlar kaloriya bilan birga oʻzgaradi. Oqsil va yogʻni vazndan, uglevodni esa qoldiq sifatida hisoblash ishonchliroq. JSST yogʻ kaloriyaning 30% idan oshmasligini, erkin shakar esa 10% dan kam boʻlishini tavsiya qiladi. 70 kg vazn va 1800 kkal da taxminan 28% oqsil, 28% yogʻ va 44% uglevod chiqadi.' },
      ],
    },
    cta: { ru: 'Тренер Formada соберёт меню под ваши граммы из еды, которая есть в Korzinka', uz: 'Formada murabbiyi grammlaringizga mos menyuni Korzinkadagi mahsulotlardan tuzadi' },
  },
  {
    slug: 'protsent-zhira', icon: 'ruler',
    fields: [sex, height,
      { id: 'neck', kind: 'num', min: 25, max: 60, value: 33, step: 0.5, label: { ru: 'Шея, см', uz: 'Boʻyin, sm' } },
      { id: 'waist', kind: 'num', min: 50, max: 180, value: 78, step: 0.5, label: { ru: 'Талия, см', uz: 'Bel, sm' } },
      { id: 'hip', kind: 'num', min: 60, max: 180, value: 100, step: 0.5, label: { ru: 'Бёдра, см (для женщин)', uz: 'Son, sm (ayollar uchun)' } }],
    out: { ru: ['Процент жира', 'Что это значит', 'Норма для вас'], uz: ['Yogʻ foizi', 'Bu nimani anglatadi', 'Siz uchun meʼyor'] },
    ru: {
      name: 'Калькулятор процента жира',
      title: 'Калькулятор процента жира у женщин и мужчин: норма',
      desc: 'Процент жира по замерам шеи, талии и бёдер. Норма у женщин 21–31%, у мужчин 14–24% (ACE). Формула ВМС США и таблица категорий.',
      h1: 'Калькулятор процента жира в организме',
      lead: 'Нужна сантиметровая лента. Замерьте шею под кадыком, талию на уровне пупка, а женщинам ещё бёдра по самой широкой части. Калькулятор оценит процент жира в теле.',
      how: 'Как считаем',
      howText: 'Используем формулу ВМС США: она оценивает жир по росту и обхватам. Точность — плюс-минус 3–4%, этого хватает, чтобы следить за изменениями. Замеряйте утром, натощак, лента ровно, без натяжения. Ориентиры ACE: у мужчин 14–24% — норма, 25% и больше — ожирение; у женщин 21–31% — норма, 32% и больше — ожирение.',
      faq: [
        { q: 'Какой процент жира нормальный для женщины?', a: 'Для взрослой женщины 21–31% по шкале ACE: 21–24% — хорошая форма, 25–31% — средний уровень. Опускаться ниже 14% надолго не стоит: это сказывается на здоровье.' },
        { q: 'Какой процент жира нормальный для мужчины?', a: '14–24% по шкале ACE: 14–17% — хорошая форма, 18–24% — средний уровень. С 25% начинается ожирение.' },
        { q: 'Какой процент жира нужен, чтобы был виден пресс?', a: 'Обычно около 10–12% у мужчин и 17–20% у женщин. У всех по-разному, это зависит и от генетики.' },
        { q: 'Насколько точен этот способ?', a: 'Ошибка — около 3–4%. Для точной цифры нужна DEXA или биоимпеданс в клинике, но следить за прогрессом по замерам вполне можно.' },
      ],
    },
    uz: {
      name: 'Yogʻ foizi kalkulyatori',
      title: 'Tanadagi yogʻ foizi kalkulyatori — oʻlchamlar boʻyicha',
      desc: 'Boʻyin, bel va son aylanasi boʻyicha yogʻ foizi. Meʼyor ayollarda 21–31%, erkaklarda 14–24% (ACE). AQSH HDK formulasi va toifalar jadvali.',
      h1: 'Tanadagi yogʻ foizi kalkulyatori',
      lead: 'Santimetr lenta kerak. Boʻyinni kekirdak ostidan, belni kindik balandligida, ayollar esa sonni eng keng joyidan oʻlchang. Kalkulyator tanadagi yogʻ foizini baholaydi.',
      how: 'Qanday hisoblaymiz',
      howText: 'AQSH Harbiy-dengiz kuchlari formulasidan foydalanamiz: u yogʻni boʻy va aylanalar boʻyicha baholaydi. Aniqligi — plyus-minus 3–4%, oʻzgarishlarni kuzatish uchun yetarli. Ertalab, nahorga oʻlchang, lenta tekis, tortmasdan. ACE moʻljallari: erkaklarda 14–24% — meʼyor, 25% va undan koʻp — semizlik; ayollarda 21–31% — meʼyor, 32% va undan koʻp — semizlik.',
      faq: [
        { q: 'Ayol uchun qanday yogʻ foizi meʼyoriy?', a: 'Katta yoshli ayol uchun ACE shkalasi boʻyicha 21–31%: 21–24% — yaxshi shakl, 25–31% — oʻrtacha daraja. Uzoq vaqt 14% dan pastga tushish kerak emas: bu sogʻliqqa taʼsir qiladi.' },
        { q: 'Erkak uchun qanday yogʻ foizi meʼyoriy?', a: 'ACE shkalasi boʻyicha 14–24%: 14–17% — yaxshi shakl, 18–24% — oʻrtacha daraja. 25% dan semizlik boshlanadi.' },
        { q: 'Press koʻrinishi uchun qancha yogʻ foizi kerak?', a: 'Odatda erkaklarda 10–12% va ayollarda 17–20% atrofida. Hammada har xil, bu genetikaga ham bogʻliq.' },
        { q: 'Bu usul qanchalik aniq?', a: 'Xato — taxminan 3–4%. Aniq raqam uchun klinikada DEXA yoki bioimpedans kerak, lekin oʻlchamlar boʻyicha natijani kuzatish mumkin.' },
      ],
    },
    cta: { ru: 'Тренер Formada запомнит ваши замеры и покажет, как уходит жир неделя за неделей', uz: 'Formada murabbiyi oʻlchamlaringizni eslab qoladi va yogʻ hafta sayin qanday ketayotganini koʻrsatadi' },
  },
  {
    slug: 'zhim', icon: 'barbell',
    fields: [
      { id: 'lift', kind: 'num', min: 5, max: 400, value: 60, step: 2.5, label: { ru: 'Вес на штанге, кг', uz: 'Shtangadagi vazn, kg' } },
      { id: 'reps', kind: 'num', min: 1, max: 12, value: 8, label: { ru: 'Сколько раз подняли', uz: 'Necha marta koʻtardingiz' } },
    ],
    out: { ru: ['Ваш максимум', 'На 5 повторений', 'На 10 повторений'], uz: ['Sizning maksimumingiz', '5 takror uchun', '10 takror uchun'] },
    ru: {
      name: 'Калькулятор максимума в жиме',
      title: 'Калькулятор максимального жима лёжа (1ПМ): таблица и формула',
      desc: 'Максимальный жим по весу и повторам: 60 кг × 8 — около 76 кг, 100 кг × 5 — около 117 кг. Таблица 1ПМ и рабочие веса для жима, приседа и становой.',
      h1: 'Калькулятор максимального жима лёжа (1ПМ)',
      lead: 'Максимальный жим лёжа (разовый максимум, 1ПМ) можно узнать без риска: 60 кг на 8 раз — это около 76 кг, 80 кг на 5 раз — около 93 кг, 100 кг на 5 раз — около 117 кг. Введите свой вес и повторения, калькулятор оценит максимум и рабочие веса.',
      how: 'Как считаем',
      howText: 'Используем формулу Эпли: максимум = вес × (1 + повторения ÷ 30). Точнее всего она работает на 3–8 повторениях. Если сделали больше 10, оценка становится грубой. Рабочие веса: на 5 повторений — около 87% максимума, на 10 — около 75%. Сколько повторений можно сделать с долей от максимума (по Эпли): 95% — около 2, 90% — 3, 85% — 5, 80% — 7–8, 75% — 10, 70% — 12–13. Проверено 16.12.2026.',
      faq: [
        { q: 'Как узнать свой максимум в жиме без риска?', a: 'Сделайте подход на 5–8 повторений до отказа с хорошей техникой и введите вес и повторения в калькулятор. Это безопаснее, чем пробовать предельный вес.' },
        { q: 'Подходит ли калькулятор для приседа и становой?', a: 'Да, формула одна для базовых упражнений со штангой. Для упражнений на тренажёрах и с гантелями оценка будет грубее.' },
        { q: 'Какой вес брать для набора мышц?', a: 'Обычно 65–80% от максимума на 8–12 повторений. Последние 1–2 повторения должны даваться тяжело.' },
        { q: 'Как рассчитать максимальный жим лёжа?', a: 'Умножьте вес на штанге на (1 + повторения ÷ 30). Пример: 70 кг на 6 раз — 70 × 1,2 = 84 кг. Это формула Эпли, калькулятор выше считает по ней.' },
        { q: 'Сколько раз можно поднять 80% от максимума?', a: 'Обычно 7–8 раз. С 90% — около 3 раз, с 70% — 12–13. У каждого по-своему: новички часто делают больше повторений, опытные — меньше.' },
      ],
    },
    uz: {
      name: 'Jim maksimumi kalkulyatori',
      title: 'Yotib jimning maksimumi: bir martalik maksimum (1TM) kalkulyatori',
      desc: 'Takrorlar soni va vazn boʻyicha yotib jim, oʻtirib-turish yoki stanovoy tortishdagi maksimumingizni hisoblang. Eng ogʻir vaznni sinab koʻrmasdan.',
      h1: 'Yotib jim, oʻtirib-turish va stanovoy uchun maksimum kalkulyatori',
      lead: 'Yotib jimdagi maksimumni (bir martalik maksimum) xavfsiz bilish mumkin: 60 kg ni 8 marta — taxminan 76 kg, 80 kg ni 5 marta — taxminan 93 kg, 100 kg ni 5 marta — taxminan 117 kg. Vazn va takrorlarni kiriting — kalkulyator maksimum va ishchi vaznlarni baholaydi.',
      how: 'Qanday hisoblaymiz',
      howText: 'Epli formulasidan foydalanamiz: maksimum = vazn × (1 + takrorlar ÷ 30). U 3–8 takrorda eng aniq ishlaydi. 10 dan koʻp qilgan boʻlsangiz, baho taxminiy boʻladi. Ishchi vaznlar: 5 takror uchun — maksimumning taxminan 87%, 10 takror uchun — taxminan 75%. Maksimumning ulushi bilan nechta takror qilish mumkin (Epli boʻyicha): 95% — taxminan 2, 90% — 3, 85% — 5, 80% — 7–8, 75% — 10, 70% — 12–13. Tekshirilgan: 16.12.2026.',
      faq: [
        { q: 'Jimdagi maksimumni xavfsiz qanday bilish mumkin?', a: 'Toʻgʻri texnika bilan 5–8 takrorli yondashuvni oxirigacha bajaring va vazn bilan takrorlarni kalkulyatorga kiriting. Bu eng ogʻir vaznni sinashdan xavfsizroq.' },
        { q: 'Kalkulyator oʻtirib-turish va stanovoy uchun ham mosmi?', a: 'Ha, shtangali asosiy mashqlar uchun formula bitta. Trenajyor va gantelli mashqlar uchun baho taxminiyroq boʻladi.' },
        { q: 'Mushak yigʻish uchun qanday vazn olish kerak?', a: 'Odatda maksimumning 65–80% i, 8–12 takror. Oxirgi 1–2 takror qiyin boʻlishi kerak.' },
        { q: 'Yotib jimdagi maksimumni qanday hisoblash mumkin?', a: 'Shtangadagi vaznni (1 + takrorlar ÷ 30) ga koʻpaytiring. Misol: 70 kg ni 6 marta — 70 × 1,2 = 84 kg. Bu Epli formulasi, yuqoridagi kalkulyator shu boʻyicha hisoblaydi.' },
        { q: 'Maksimumning 80% ini necha marta koʻtarish mumkin?', a: 'Odatda 7–8 marta. 90% bilan — taxminan 3 marta, 70% bilan — 12–13. Har kimda har xil: yangi boshlaganlar koʻpincha koʻproq, tajribalilar kamroq takror qiladi.' },
      ],
    },
    cta: { ru: 'Тренер Formada запомнит ваши веса и подскажет, когда добавлять на штангу', uz: 'Formada murabbiyi vaznlaringizni eslab qoladi va shtangaga qachon qoʻshishni aytadi' },
  },
  {
    slug: 'voda', icon: 'droplet',
    fields: [weight, { id: 'train', kind: 'num', min: 0, max: 4, value: 1, step: 0.5, label: { ru: 'Тренировка в день, часов', uz: 'Kunlik mashgʻulot, soat' } },
      { id: 'heat', kind: 'sel', value: '0', label: { ru: 'Погода', uz: 'Ob-havo' }, options: [{ v: '0', t: { ru: 'Обычная', uz: 'Oddiy' } }, { v: '1', t: { ru: 'Жара (лето в Ташкенте)', uz: 'Issiq (Toshkent yozi)' } }] }],
    out: { ru: ['Воды в день', 'Стаканов по 250 мл', 'Из них на тренировку'], uz: ['Kuniga suv', '250 ml li stakan', 'Shundan mashgʻulotga'] },
    ru: {
      name: 'Калькулятор нормы воды',
      title: 'Сколько воды пить в день по весу: таблица и калькулятор',
      desc: 'Посчитайте свою норму воды в день по весу, тренировкам и жаре. Литры и стаканы — в одном калькуляторе.',
      h1: 'Сколько воды пить в день по весу: калькулятор',
      lead: 'Норма воды — 30 мл на килограмм веса: при 60 кг это 1,8 л в день, при 70 кг — 2,1 л, при 80 кг — 2,4 л, при 90 кг — 2,7 л. Тренировка добавляет 0,5 л за час, жара — ещё 0,5 л. Введите вес — калькулятор посчитает точнее.',
      how: 'Как считаем',
      howText: 'База — 30 мл на килограмм веса. За каждый час тренировки добавляем 0,5 л, в жару — ещё 0,5 л. Чай, суп и фрукты тоже дают воду, так что пить строго литрами не обязательно. Простой ориентир: светлая моча и нет жажды. Норма в обычный день без тренировки: 50 кг — 1,5 л (6 стаканов), 60 кг — 1,8 л (7), 70 кг — 2,1 л (8), 80 кг — 2,4 л (10), 90 кг — 2,7 л (11), 100 кг — 3,0 л (12). Проверено 16.12.2026.',
      faq: [
        { q: 'Сколько воды пить, чтобы похудеть?', a: 'Вода сама жир не сжигает, но помогает меньше путать жажду с голодом. Пейте свою норму и стакан воды перед едой.' },
        { q: 'Чай и кофе считаются за воду?', a: 'Частично да. Чай и кофе тоже дают жидкость, но основную норму лучше пить обычной водой.' },
        { q: 'Можно ли выпить слишком много воды?', a: 'Да, если за короткое время выпить очень много. Пейте равномерно в течение дня, а не литрами сразу.' },
      ],
    },
    uz: {
      name: 'Suv meʼyori kalkulyatori',
      title: 'Kuniga qancha suv ichish kerak: vazn boʻyicha jadval va kalkulyator',
      desc: 'Vazn, mashgʻulot va issiqqa qarab kunlik suv meʼyoringizni hisoblang. Litr va stakanlar — bitta kalkulyatorda.',
      h1: 'Kuniga qancha suv ichish kerak: kalkulyator',
      lead: 'Suv meʼyori — har kilogramm vaznga 30 ml: 60 kg da kuniga 1,8 l, 70 kg da 2,1 l, 80 kg da 2,4 l, 90 kg da 2,7 l. Mashgʻulot soatiga 0,5 l, issiq esa yana 0,5 l qoʻshadi. Vazningizni kiriting — kalkulyator aniqroq hisoblaydi.',
      how: 'Qanday hisoblaymiz',
      howText: 'Asos — har kilogramm vaznga 30 ml. Har bir soat mashgʻulot uchun 0,5 l, issiqda yana 0,5 l qoʻshamiz. Choy, shoʻrva va mevalar ham suv beradi, shuning uchun qatʼiy litrlab ichish shart emas. Oddiy moʻljal: siydik och rangda va chanqoq yoʻq. Mashgʻulotsiz oddiy kunda meʼyor: 50 kg — 1,5 l (6 stakan), 60 kg — 1,8 l (7), 70 kg — 2,1 l (8), 80 kg — 2,4 l (10), 90 kg — 2,7 l (11), 100 kg — 3,0 l (12). Tekshirilgan: 16.12.2026.',
      faq: [
        { q: 'Ozish uchun qancha suv ichish kerak?', a: 'Suv oʻzi yogʻni yoqmaydi, lekin chanqoqni ochlik bilan adashtirmaslikka yordam beradi. Meʼyoringizni iching va ovqatdan oldin bir stakan suv iching.' },
        { q: 'Choy va qahva suv hisoblanadimi?', a: 'Qisman ha. Choy va qahva ham suyuqlik beradi, lekin asosiy meʼyorni oddiy suv bilan ichgan maʼqul.' },
        { q: 'Juda koʻp suv ichib qoʻyish mumkinmi?', a: 'Ha, qisqa vaqtda juda koʻp ichilsa. Kun davomida bir tekis iching, birdaniga litrlab emas.' },
      ],
    },
    cta: { ru: 'Тренер Formada напомнит выпить воды и проследит за питанием', uz: 'Formada murabbiyi suv ichishni eslatadi va ovqatlanishni kuzatadi' },
  },
  {
    slug: 'belok', icon: 'egg',
    fields: [weight, goal, { id: 'act', kind: 'sel', value: '1', label: { ru: 'Тренировки', uz: 'Mashgʻulotlar' }, options: [
      { v: '0', t: { ru: 'Не тренируюсь', uz: 'Mashq qilmayman' } },
      { v: '1', t: { ru: '2–3 раза в неделю', uz: 'Haftasiga 2–3 marta' } },
      { v: '2', t: { ru: '4 и больше раз в неделю', uz: 'Haftasiga 4 va undan koʻp' } }] }],
    out: { ru: ['Белка в день', 'Это примерно', 'На один приём пищи'], uz: ['Kuniga oqsil', 'Bu taxminan', 'Bir ovqatlanishga'] },
    ru: {
      name: 'Калькулятор белка',
      title: 'Калькулятор белка в день: норма по весу и цели (таблица)',
      desc: 'Норма белка в день: 1,2–2 г на кг веса. При 60 кг это 72–120 г, при 80 кг — 96–160 г. Калькулятор для похудения и набора мышц, таблица.',
      h1: 'Калькулятор белка в день: сколько нужно по весу',
      lead: 'Норма белка в день — от 1,2 г на кг веса без тренировок до 2 г при похудении с частыми тренировками. Человеку 60 кг нужно 72–120 г, 70 кг — 84–140 г, 80 кг — 96–160 г. Введите вес, цель и число тренировок: калькулятор даст точную цифру и разложит её по приёмам пищи.',
      how: 'Как считаем',
      howText: 'Без тренировок хватает 1,2 г белка на кг веса. При 2–3 тренировках в неделю — 1,6 г, при 4 и больше — 1,8 г. При похудении добавляем 0,2 г: белок помогает сохранить мышцы на дефиците. Для сравнения: в 100 г куриной грудки около 23 г белка, в одном яйце — около 6 г, в 100 г творога 5% — около 17 г.',
      faq: [
        { q: 'Можно ли набрать норму белка без протеина?', a: 'Да. Протеин — просто удобная еда. Курица, яйца, творог, рыба, говядина и бобовые закрывают норму без добавок.' },
        { q: 'Сколько белка усваивается за один раз?', a: 'Организм усваивает весь белок, просто медленнее. Удобно делить норму на 3–4 приёма по 25–40 г.' },
        { q: 'Вредно ли много белка?', a: 'Для здорового человека 1,6–2 г на кг безопасны. При болезнях почек норму обсуждают с врачом.' },
        { q: 'Сколько белка в день нужно для похудения?', a: 'При похудении белка нужно больше обычного: 1,4 г на кг без тренировок и 1,8–2 г с тренировками. Для 70 кг это 98–140 г в день. Белок дольше держит сытость и помогает не терять мышцы на дефиците калорий.' },
        { q: 'Сколько белка нужно для набора мышечной массы?', a: 'Около 1,6–1,8 г на кг веса при 2–4 тренировках в неделю: для 70 кг это 112–126 г. Больше 2 г на кг мышцы почти не прибавляет, важнее тренировки и достаточно калорий.' },
        { q: 'Сколько белка нужно женщине в день?', a: 'Норма считается по весу, а не по полу. Женщине 60 кг без тренировок нужно около 72 г белка, при тренировках 2–3 раза в неделю — около 96 г. Беременным и кормящим норму подбирает врач.' },
      ],
    },
    uz: {
      name: 'Oqsil kalkulyatori',
      title: 'Oqsil kalkulyatori: kuniga qancha oqsil kerak (jadval)',
      desc: 'Kunlik oqsil meʼyori: vaznning har kg iga 1,2–2 g. 60 kg da 72–120 g, 80 kg da 96–160 g. Ozish va mushak yigʻish uchun kalkulyator, jadval.',
      h1: 'Kuniga qancha oqsil kerak: kalkulyator',
      lead: 'Kunlik oqsil meʼyori — mashqsiz har kg vaznga 1,2 g dan tez-tez mashq qilib ozishda 2 g gacha. 60 kg odamga 72–120 g, 70 kg ga 84–140 g, 80 kg ga 96–160 g kerak. Vazn, maqsad va mashqlar sonini kiriting: kalkulyator aniq raqamni beradi va uni ovqatlanishlarga boʻlib koʻrsatadi.',
      how: 'Qanday hisoblaymiz',
      howText: 'Mashgʻulotsiz har kg vaznga 1,2 g oqsil yetadi. Haftasiga 2–3 mashgʻulotda — 1,6 g, 4 va undan koʻpda — 1,8 g. Ozishda 0,2 g qoʻshamiz: oqsil kamomadda mushaklarni saqlashga yordam beradi. Taqqoslash uchun: 100 g tovuq koʻkragida taxminan 23 g oqsil, bitta tuxumda — taxminan 6 g, 100 g 5% li tvorogda — taxminan 17 g.',
      faq: [
        { q: 'Proteinsiz oqsil meʼyorini yigʻsa boʻladimi?', a: 'Ha. Protein — shunchaki qulay ovqat. Tovuq, tuxum, tvorog, baliq, mol goʻshti va dukkaklilar meʼyorni qoʻshimchalarsiz yopadi.' },
        { q: 'Bir martada qancha oqsil hazm boʻladi?', a: 'Organizm hamma oqsilni hazm qiladi, faqat sekinroq. Meʼyorni 25–40 g dan 3–4 ovqatlanishga boʻlish qulay.' },
        { q: 'Koʻp oqsil zararlimi?', a: 'Sogʻlom odam uchun har kg ga 1,6–2 g xavfsiz. Buyrak kasalliklarida meʼyorni shifokor bilan kelishiladi.' },
        { q: 'Ozish uchun kuniga qancha oqsil kerak?', a: 'Ozishda oqsil odatdagidan koʻproq kerak: mashqsiz har kg ga 1,4 g, mashq bilan 1,8–2 g. 70 kg uchun bu kuniga 98–140 g. Oqsil uzoqroq toʻqlik beradi va kamomadda mushaklarni saqlaydi.' },
        { q: 'Mushak yigʻish uchun qancha oqsil kerak?', a: 'Haftasiga 2–4 mashgʻulotda har kg vaznga taxminan 1,6–1,8 g: 70 kg uchun 112–126 g. Har kg ga 2 g dan koʻpi mushakni deyarli oshirmaydi, mashq va yetarli kaloriya muhimroq.' },
        { q: 'Ayolga kuniga qancha oqsil kerak?', a: 'Meʼyor jinsga emas, vaznga qarab hisoblanadi. 60 kg ayolga mashqsiz taxminan 72 g, haftasiga 2–3 mashgʻulotda taxminan 96 g oqsil kerak. Homilador va emizikli ayollarga meʼyorni shifokor belgilaydi.' },
      ],
    },
    cta: { ru: 'Тренер Formada посчитает белок по фото тарелки и скажет, сколько ещё добрать', uz: 'Formada murabbiyi likopcha suratidan oqsilni hisoblaydi va yana qancha kerakligini aytadi' },
  },
  {
    slug: 'idealnyy-ves', icon: 'scale',
    fields: [sex, height],
    out: { ru: ['По формуле Девайна', 'Разброс четырёх формул', 'Здоровый вес по ИМТ'], uz: ['Devine formulasi boʻyicha', 'Toʻrt formula oraligʻi', 'TVI boʻyicha sogʻlom vazn'] },
    ru: {
      name: 'Калькулятор идеального веса',
      title: 'Идеальный вес по росту и возрасту: калькулятор и таблица',
      desc: 'Какой вес считается идеальным для вашего роста: расчёт по четырём медицинским формулам и диапазон здорового веса по ИМТ. Для мужчин и женщин.',
      h1: 'Идеальный вес по росту и возрасту: калькулятор',
      lead: 'Выберите пол и введите рост. Покажем идеальный вес по формуле Девайна, разброс четырёх известных формул и диапазон здорового веса по ИМТ — между ними и ищите свою цифру.',
      how: 'Как считается идеальный вес',
      howText: 'Все четыре формулы берут за основу рост 152,4 см (5 футов) и прибавляют вес за каждый дюйм (2,54 см) сверх него. Девайн (1974): мужчины 50 кг + 2,3 кг за дюйм, женщины 45,5 кг + 2,3 кг. Робинсон (1983): мужчины 52 + 1,9, женщины 49 + 1,7. Миллер (1983): мужчины 56,2 + 1,41, женщины 53,1 + 1,36. Хамви (1964): мужчины 48 + 2,7, женщины 45,5 + 2,2. Формулу Девайна врачи до сих пор используют для расчёта доз лекарств, поэтому она самая известная. Пример: женщина ростом 165 см — это 65 дюймов, на 5 больше базы, 45,5 + 5 × 2,3 ≈ 57 кг. Диапазон по ИМТ — это вес, при котором индекс массы тела от 18,5 до 24,9 (норма ВОЗ). Формулы не учитывают мышцы и телосложение, поэтому это ориентир, а не приговор.',
      faq: [
        { q: 'Какая формула идеального веса самая точная?', a: 'Точной для всех нет: формулы выведены на средних людях и не видят мышцы. Чаще всего используют формулу Девайна. Надёжнее смотреть сразу на разброс формул и на диапазон здорового веса по ИМТ.' },
        { q: 'Какой идеальный вес при росте 170 см?', a: 'По Девайну: для мужчины около 66 кг, для женщины около 61 кг. Здоровый диапазон по ИМТ для роста 170 см — от 53 до 72 кг.' },
        { q: 'Как узнать идеальный вес по росту и возрасту?', a: 'Найдите свой рост и возраст в таблице ниже: при росте 160 см в 30 лет ориентир 51–64 кг, в 60 лет — 59–72 кг. Формулы Девайна и других возраст не учитывают, поэтому для возраста берут коридоры ИМТ: с годами допустимый вес чуть выше.' },
        { q: 'Что делать, если мой вес выше идеального?', a: 'Если вес в пределах нормы ИМТ, менять ничего не обязательно. Если выше — посчитайте дневную норму калорий и держите небольшой дефицит: 0,5–1 кг в неделю — безопасный темп.' },
      ],
    },
    uz: {
      name: 'Ideal vazn kalkulyatori',
      title: 'Boʻy va yoshga qarab ideal vazn: kalkulyator va jadval',
      desc: 'Boʻyingiz uchun qanday vazn ideal hisoblanadi: toʻrtta tibbiy formula boʻyicha hisob va TVI boʻyicha sogʻlom vazn oraligʻi. Erkaklar va ayollar uchun.',
      h1: 'Boʻy va yoshga qarab ideal vazn: kalkulyator',
      lead: 'Jinsni tanlang va boʻyingizni kiriting. Devine formulasi boʻyicha ideal vazn, toʻrtta mashhur formula oraligʻi va TVI boʻyicha sogʻlom vazn oraligʻini koʻrsatamiz — oʻz raqamingizni shular orasidan qidiring.',
      how: 'Ideal vazn qanday hisoblanadi',
      howText: 'Toʻrttala formula ham 152,4 sm (5 fut) boʻyni asos qilib oladi va undan ortiq har bir dyuym (2,54 sm) uchun vazn qoʻshadi. Devine (1974): erkaklar 50 kg + har dyuymga 2,3 kg, ayollar 45,5 kg + 2,3 kg. Robinson (1983): erkaklar 52 + 1,9, ayollar 49 + 1,7. Miller (1983): erkaklar 56,2 + 1,41, ayollar 53,1 + 1,36. Hamwi (1964): erkaklar 48 + 2,7, ayollar 45,5 + 2,2. Devine formulasidan shifokorlar hozir ham dori dozasini hisoblashda foydalanadi, shuning uchun u eng mashhuri. Misol: boʻyi 165 sm ayol — bu 65 dyuym, asosdan 5 ta koʻp, 45,5 + 5 × 2,3 ≈ 57 kg. TVI oraligʻi — tana vazni indeksi 18,5 dan 24,9 gacha boʻladigan vazn (JSST meʼyori). Formulalar mushak va tana tuzilishini hisobga olmaydi, shuning uchun bu hukm emas, moʻljal.',
      faq: [
        { q: 'Ideal vaznning qaysi formulasi eng aniq?', a: 'Hamma uchun aniq formula yoʻq: ular oʻrtacha odamlarda chiqarilgan va mushakni koʻrmaydi. Koʻpincha Devine formulasi ishlatiladi. Formulalar oraligʻi va TVI boʻyicha sogʻlom vaznga birga qarash ishonchliroq.' },
        { q: '170 sm boʻyda ideal vazn qancha?', a: 'Devine boʻyicha: erkak uchun taxminan 66 kg, ayol uchun taxminan 61 kg. 170 sm boʻy uchun TVI boʻyicha sogʻlom oraliq — 53 dan 72 kg gacha.' },
        { q: 'Boʻy va yoshga qarab ideal vaznni qanday bilish mumkin?', a: 'Pastdagi jadvaldan boʻy va yoshingizni toping: 160 sm boʻyda 30 yoshda moʻljal 51–64 kg, 60 yoshda — 59–72 kg. Devine va boshqa formulalar yoshni hisobga olmaydi, shuning uchun yosh uchun TVI oraliqlari olinadi: yillar oʻtib ruxsat etilgan vazn biroz yuqori.' },
        { q: 'Vaznim idealdan yuqori boʻlsa nima qilish kerak?', a: 'Agar vazn TVI meʼyori ichida boʻlsa, hech narsani oʻzgartirish shart emas. Yuqori boʻlsa — kunlik kaloriya meʼyorini hisoblang va kichik kamomad saqlang: haftasiga 0,5–1 kg — xavfsiz surʼat.' },
      ],
    },
    cta: { ru: 'Тренер Formada доведёт до вашего веса: посчитает калории по фото и напомнит о тренировке', uz: 'Formada murabbiyi sizni oʻz vazningizga yetkazadi: suratdan kaloriyani hisoblaydi va mashgʻulotni eslatadi' },
  },
  {
    slug: 'deficit-kalorii', icon: 'flame',
    fields: [weight, { id: 'tdee', kind: 'num', min: 1200, max: 5000, value: 2200, step: 10, label: { ru: 'Ваша норма калорий в день', uz: 'Kunlik kaloriya meʼyoringiz' } },
      { id: 'lose', kind: 'num', min: 1, max: 60, value: 5, step: 0.5, label: { ru: 'Сколько кг хотите сбросить', uz: 'Necha kg tashlamoqchisiz' } },
      { id: 'pace', kind: 'sel', value: '0.5', label: { ru: 'Темп похудения', uz: 'Ozish surʼati' }, options: [
        { v: '0.25', t: { ru: 'Спокойный: 0,25 кг в неделю', uz: 'Sekin: haftasiga 0,25 kg' } },
        { v: '0.5', t: { ru: 'Умеренный: 0,5 кг в неделю', uz: 'Oʻrtacha: haftasiga 0,5 kg' } },
        { v: '0.75', t: { ru: 'Быстрый: 0,75 кг в неделю', uz: 'Tez: haftasiga 0,75 kg' } }] }],
    out: { ru: ['Есть в день', 'Дефицит в день', 'Срок до цели'], uz: ['Kuniga yeyish', 'Kunlik kamomad', 'Maqsadgacha muddat'] },
    ru: {
      name: 'Калькулятор дефицита калорий',
      title: 'Рассчитать дефицит калорий для похудения: калькулятор',
      desc: 'Минус 0,5 кг в неделю — дефицит 550 ккал в день. Калькулятор дефицита калорий онлайн и таблица: сколько есть при вашей норме.',
      h1: 'Калькулятор дефицита калорий для похудения',
      lead: 'Введите свою норму калорий (её покажет калькулятор калорий), сколько килограммов хотите сбросить и выберите темп. Получите, сколько ккал есть в день и за сколько недель дойдёте до цели.',
      how: 'Как считается дефицит калорий',
      howText: 'Дефицит калорий — это когда вы едите меньше, чем тратите. Для сжигания 1 кг жировой массы нужен дефицит примерно 7700 ккал. Темп 0,5 кг в неделю — это 3850 ккал в неделю, то есть около 550 ккал в день. Из нормы вычитаем дефицит и получаем, сколько есть. Ниже 1200 ккал в день без врача опускаться не стоит, поэтому калькулятор не показывает меньше этого. Вес уходит не по прямой: первые недели уходит вода, потом темп выравнивается.',
      faq: [
        { q: 'Какой дефицит калорий нужен, чтобы худеть?', a: 'Безопасный дефицит — 10–20% от нормы, обычно 300–600 ккал в день. Это даёт минус 0,25–0,75 кг в неделю.' },
        { q: 'Сколько калорий есть в день, чтобы похудеть?', a: 'Норма минус дефицит. Например, при норме 2200 ккал и темпе 0,5 кг в неделю — около 1650 ккал в день.' },
        { q: 'Можно ли худеть быстрее?', a: 'Быстрее 1 кг в неделю худеть не стоит: уходят мышцы, растёт усталость, вес возвращается. Если нужно больше — сначала к врачу.' },
        { q: 'Какой дефицит калорий нужен для похудения на 1 кг в неделю?', a: 'Около 1100 ккал в день (7700 ккал за неделю). Для большинства это слишком много: при норме 2200 ккал останется всего 1100 ккал еды. Надёжнее темп 0,5 кг в неделю — минус 550 ккал в день.' },
        { q: 'На сколько можно похудеть на дефиците калорий за месяц?', a: 'При дефиците 500 ккал в день — примерно на 2 кг жира за месяц, при 750 ккал — почти на 3 кг. В первые недели весы покажут больше из-за воды.' },
      ],
    },
    uz: {
      name: 'Kaloriya kamomadi kalkulyatori',
      title: 'Kaloriya kamomadi kalkulyatori: ozish uchun qancha yeyish kerak',
      desc: 'Haftasiga 0,5 kg ozish — kuniga 550 kkal kamomad. Kaloriya kamomadi kalkulyatori va jadval: meʼyoringizda kuniga qancha yeyish kerak.',
      h1: 'Ozish uchun kaloriya kamomadi kalkulyatori',
      lead: 'Kunlik kaloriya meʼyoringizni (uni kaloriya kalkulyatori koʻrsatadi), necha kilogramm tashlamoqchi ekaningizni kiriting va surʼatni tanlang. Kuniga necha kkal yeyish va maqsadga necha haftada yetishingizni olasiz.',
      how: 'Kaloriya kamomadi qanday hisoblanadi',
      howText: 'Kaloriya kamomadi — sarflagandan kam yeyishingiz. 1 kg yogʻ massasini yoqish uchun taxminan 7700 kkal kamomad kerak. Haftasiga 0,5 kg surʼat — haftasiga 3850 kkal, yaʼni kuniga taxminan 550 kkal. Meʼyordan kamomadni ayirib, qancha yeyishni olamiz. Shifokorsiz kuniga 1200 kkaldan pastga tushmaslik kerak, shuning uchun kalkulyator bundan kam koʻrsatmaydi. Vazn tekis tushmaydi: dastlabki haftalarda suv ketadi, keyin surʼat tekislanadi.',
      faq: [
        { q: 'Ozish uchun qancha kaloriya kamomadi kerak?', a: 'Xavfsiz kamomad — meʼyorning 10–20 foizi, odatda kuniga 300–600 kkal. Bu haftasiga 0,25–0,75 kg kamayish beradi.' },
        { q: 'Ozish uchun kuniga necha kaloriya yeyish kerak?', a: 'Meʼyor minus kamomad. Masalan, meʼyor 2200 kkal va surʼat haftasiga 0,5 kg boʻlsa — kuniga taxminan 1650 kkal.' },
        { q: 'Tezroq ozsa boʻladimi?', a: 'Haftasiga 1 kg dan tez ozmaslik kerak: mushak ketadi, charchoq oshadi, vazn qaytadi. Koʻproq kerak boʻlsa — avval shifokorga.' },
        { q: 'Haftasiga 1 kg ozish uchun qancha kaloriya kamomadi kerak?', a: 'Kuniga taxminan 1100 kkal (haftasiga 7700 kkal). Koʻpchilik uchun bu juda koʻp: meʼyor 2200 kkal boʻlsa, atigi 1100 kkal ovqat qoladi. Haftasiga 0,5 kg surʼat ishonchliroq — kuniga minus 550 kkal.' },
        { q: 'Kaloriya kamomadida bir oyda qancha ozish mumkin?', a: 'Kuniga 500 kkal kamomadda oyiga taxminan 2 kg yogʻ, 750 kkal da — qariyb 3 kg. Dastlabki haftalarda suv hisobiga tarozi koʻproq koʻrsatadi.' },
      ],
    },
    cta: { ru: 'Тренер Formada посчитает калории по фото тарелки и скажет, укладываетесь ли вы в дефицит', uz: 'Formada murabbiyi likopcha suratidan kaloriyani hisoblaydi va kamomadga sigʻayotganingizni aytadi' },
  },
  {
    slug: 'shagi-v-kalorii', icon: 'run',
    fields: [{ id: 'steps', kind: 'num', min: 500, max: 60000, value: 10000, step: 500, label: { ru: 'Шагов за день', uz: 'Kunlik qadamlar' } }, weight, height],
    out: { ru: ['Сожжёте калорий', 'Пройдёте', 'Времени в пути'], uz: ['Yoqiladigan kaloriya', 'Bosib oʻtasiz', 'Yoʻlda boʻlish vaqti'] },
    ru: {
      name: 'Калькулятор шагов в калории',
      title: 'Шаги в калории: сколько калорий сжигают 10 000 шагов',
      desc: 'Переведите шаги в калории и километры по вашему весу и росту. Сколько калорий сжигают 10 000 шагов и сколько километров это в пути.',
      h1: 'Шаги в калории: калькулятор',
      lead: 'Введите количество шагов, свой вес и рост. Калькулятор покажет, сколько калорий вы потратите, сколько километров пройдёте и сколько времени это займёт.',
      how: 'Как считаем',
      howText: 'Длина шага — около 41,5% от роста: при росте 170 см это примерно 70 см. Расход — около 0,5 ккал на килограмм веса на каждый километр обычной ходьбы. Например, 10 000 шагов при весе 70 кг и росте 170 см — около 7 км и 250 ккал. Темп берём 100 шагов в минуту: это обычная неспешная ходьба. Расчёт приблизительный: на горке, с сумкой или в быстром темпе калорий уходит больше.',
      faq: [
        { q: 'Сколько калорий сжигают 10 000 шагов?', a: 'В среднем 250–450 ккал, в зависимости от веса: чем вы тяжелее, тем больше расход. При весе 70 кг — около 250–300 ккал.' },
        { q: 'Сколько километров в 10 000 шагов?', a: 'Обычно 6–8 км, это зависит от роста и длины шага. При росте 170 см — около 7 км.' },
        { q: 'Помогает ли ходьба похудеть?', a: 'Да, но слабее диеты: 10 000 шагов — это примерно один небольшой перекус. Лучше всего работает сочетание шагов и небольшого дефицита калорий.' },
      ],
    },
    uz: {
      name: 'Qadamlarni kaloriyaga aylantirish kalkulyatori',
      title: 'Qadamlar kaloriyaga: 10 000 qadam necha kaloriya yoqadi',
      desc: 'Qadamlarni vazn va boʻyingiz boʻyicha kaloriya va kilometrga aylantiring. 10 000 qadam necha kaloriya yoqadi va necha kilometr boʻladi.',
      h1: 'Qadamlar kaloriyaga: kalkulyator',
      lead: 'Qadamlar sonini, vazn va boʻyingizni kiriting. Kalkulyator qancha kaloriya sarflashingizni, necha kilometr yurishingizni va bunga qancha vaqt ketishini koʻrsatadi.',
      how: 'Qanday hisoblaymiz',
      howText: 'Qadam uzunligi — boʻyning taxminan 41,5 foizi: 170 sm boʻyda bu taxminan 70 sm. Sarf — oddiy yurishning har kilometriga har kg vaznga taxminan 0,5 kkal. Masalan, 70 kg vazn va 170 sm boʻyda 10 000 qadam — taxminan 7 km va 250 kkal. Surʼatni daqiqasiga 100 qadam deb olamiz: bu oddiy, shoshilmay yurish. Hisob taxminiy: yoqori joyda, sumka bilan yoki tez yurganda kaloriya koʻproq ketadi.',
      faq: [
        { q: '10 000 qadam necha kaloriya yoqadi?', a: 'Oʻrtacha 250–450 kkal, vazningizga qarab: qanchalik ogʻir boʻlsangiz, sarf shuncha koʻp. 70 kg vaznda — taxminan 250–300 kkal.' },
        { q: '10 000 qadam necha kilometr?', a: 'Odatda 6–8 km, bu boʻy va qadam uzunligiga bogʻliq. 170 sm boʻyda — taxminan 7 km.' },
        { q: 'Yurish ozishga yordam beradimi?', a: 'Ha, lekin dietadan zaifroq: 10 000 qadam taxminan bitta kichik gazak. Qadamlar va kichik kaloriya kamomadi birga eng yaxshi ishlaydi.' },
      ],
    },
    cta: { ru: 'Тренер Formada поставит цель по шагам и напомнит пройтись вечером', uz: 'Formada murabbiyi qadamlar maqsadini qoʻyadi va kechqurun sayr qilishni eslatadi' },
  },
  {
    slug: 'temp-bega', icon: 'run',
    fields: [{ id: 'dist', kind: 'num', min: 0.5, max: 100, value: 5, step: 0.1, label: { ru: 'Дистанция, км', uz: 'Masofa, km' } },
      { id: 'min', kind: 'num', min: 0, max: 600, value: 30, label: { ru: 'Время: минуты', uz: 'Vaqt: daqiqa' } },
      { id: 'sec', kind: 'num', min: 0, max: 59, value: 0, label: { ru: 'Время: секунды', uz: 'Vaqt: soniya' } }],
    out: { ru: ['Темп, мин на км', 'Скорость, км/ч', 'Полумарафон в этом темпе'], uz: ['Surʼat, 1 km ga daqiqa', 'Tezlik, km/soat', 'Shu surʼatda yarim marafon'] },
    ru: {
      name: 'Калькулятор темпа бега',
      title: 'Калькулятор темпа бега: темп, скорость и время на дистанцию',
      desc: 'Введите дистанцию и время — узнайте темп бега в минутах на километр, скорость в км/ч и время полумарафона в таком темпе.',
      h1: 'Калькулятор темпа бега',
      lead: 'Введите дистанцию в километрах и время, за которое пробежали. Калькулятор покажет темп (минуты на километр), скорость в км/ч и за сколько вы пробежали бы полумарафон в таком темпе.',
      how: 'Как считается темп',
      howText: 'Темп — это время на один километр: время делим на дистанцию. Например, 5 км за 30 минут — темп 6:00 на километр. Скорость — километры, делённые на часы: 5 км за 0,5 часа — 10 км/ч. Для полумарафона (21,1 км) время считаем по тому же темпу, но на длинной дистанции темп обычно чуть падает, так что реальный результат будет немного хуже.',
      faq: [
        { q: 'Какой темп бега считается хорошим для новичка?', a: 'Для начинающего нормальный темп — 6:30–7:30 на километр. Главное — чтобы можно было говорить на бегу.' },
        { q: 'Как перевести темп в скорость?', a: '60 делим на темп в минутах. Темп 6:00 — это 10 км/ч, темп 5:00 — 12 км/ч.' },
        { q: 'Сколько бежать 5 км за 30 минут — это хорошо?', a: 'Да, 5 км за 30 минут (темп 6:00) — хороший результат для начинающего. Это скорость 10 км/ч.' },
      ],
    },
    uz: {
      name: 'Yugurish surʼati kalkulyatori',
      title: 'Yugurish surʼati kalkulyatori: surʼat, tezlik va masofaga vaqt',
      desc: 'Masofa va vaqtni kiriting — yugurish surʼatini 1 km ga daqiqada, tezlikni km/soatda va shu surʼatda yarim marafon vaqtini bilib oling.',
      h1: 'Yugurish surʼati kalkulyatori',
      lead: 'Masofani kilometrda va yugurgan vaqtingizni kiriting. Kalkulyator surʼatni (1 km ga daqiqa), tezlikni km/soatda va shu surʼatda yarim marafonni qancha vaqtda yugurishingizni koʻrsatadi.',
      how: 'Surʼat qanday hisoblanadi',
      howText: 'Surʼat — bir kilometrga ketgan vaqt: vaqtni masofaga boʻlamiz. Masalan, 5 km ni 30 daqiqada — surʼat 1 km ga 6:00. Tezlik — kilometrlarni soatlarga boʻlish: 5 km ni 0,5 soatda — 10 km/soat. Yarim marafon (21,1 km) vaqtini ham shu surʼat bilan hisoblaymiz, lekin uzoq masofada surʼat odatda biroz pasayadi, shuning uchun haqiqiy natija sal yomonroq boʻladi.',
      faq: [
        { q: 'Yangi boshlovchi uchun qanday yugurish surʼati yaxshi?', a: 'Boshlovchi uchun 1 km ga 6:30–7:30 oddiy surʼat. Asosiysi — yugurganda gaplasha olish.' },
        { q: 'Surʼatni tezlikka qanday aylantiriladi?', a: '60 ni daqiqadagi surʼatga boʻlamiz. 6:00 surʼat — 10 km/soat, 5:00 surʼat — 12 km/soat.' },
        { q: '5 km ni 30 daqiqada yugurish yaxshimi?', a: 'Ha, 5 km ni 30 daqiqada (surʼat 6:00) boshlovchi uchun yaxshi natija. Bu 10 km/soat tezlik.' },
      ],
    },
    cta: { ru: 'Тренер Formada составит план бега под ваш темп и подскажет, как бежать быстрее', uz: 'Formada murabbiyi surʼatingizga mos yugurish rejasini tuzadi va qanday tezroq yugurishni aytadi' },
  },
  {
    slug: 'pulsovye-zony', icon: 'heart',
    fields: [{ id: 'age', kind: 'num', min: 10, max: 90, value: 30, label: { ru: 'Возраст, лет', uz: 'Yosh' } }],
    out: { ru: ['Максимальный пульс', 'Жиросжигающая зона (60–70%)', 'Кардио-зона (70–85%)'], uz: ['Maksimal puls', 'Yogʻ yoqish zonasi (60–70%)', 'Kardio zona (70–85%)'] },
    ru: {
      name: 'Калькулятор пульсовых зон',
      title: 'Калькулятор пульса для сжигания жира: таблица по возрасту',
      desc: 'Рассчитать пульс для жиросжигания онлайн: введите возраст — получите зону 60–70% от максимума. Таблица пульса по возрасту от 20 до 70 лет и формула расчёта.',
      h1: 'Пульс для жиросжигания по возрасту: калькулятор',
      lead: 'Пульс для жиросжигания — 60–70% от максимального: в 30 лет это 112–131 удар в минуту, в 40 лет — 108–126, в 50 лет — 104–121. Введите возраст, и калькулятор покажет вашу зону.',
      how: 'Как считаются пульсовые зоны',
      howText: 'Максимальный пульс считаем по формуле Танаки: 208 минус 0,7 от возраста. Для 30 лет это 187 ударов в минуту. Зона жиросжигания — 60–70% от максимума (лёгкая нагрузка, можно говорить), кардио-зона — 70–85% (дышать тяжело, но можно держать 20–40 минут). Выше 85% — зона высокой интенсивности, для коротких интервалов. Формула — среднее по большим группам людей; у каждого свой максимум может отличаться на 10–15 ударов. Пульс для жиросжигания по возрасту (удары в минуту, по формуле Танаки): 20 лет — максимум 194, зона 116–136; 30 лет — 187, зона 112–131; 40 лет — 180, зона 108–126; 50 лет — 173, зона 104–121; 60 лет — 166, зона 100–116. Проверено 16.12.2026.',
      faq: [
        { q: 'Какой пульс считается нормой при беге?', a: 'Для оздоровительного бега — 60–80% от максимума. Для 30 лет это примерно 112–150 ударов в минуту.' },
        { q: 'Какой пульс нужен для сжигания жира?', a: 'Жиросжигающая зона — 60–70% от максимального пульса. Но жир сгорает и в более высоких зонах: итог зависит от общего расхода калорий.' },
        { q: 'Как узнать свой максимальный пульс?', a: 'Точно — только на нагрузочном тесте у врача. Формула по возрасту даёт ориентир с погрешностью 10–15 ударов.' },
        { q: 'Как рассчитать пульс для сжигания жира?', a: 'Отнимите от 208 возраст, умноженный на 0,7, — это максимум. Умножьте его на 0,6 и на 0,7. Пример для 35 лет: 208 − 24,5 = 183,5; зона жиросжигания — 110–128 ударов в минуту.' },
        { q: 'Какой пульс для жиросжигания у женщин?', a: 'Для женщин точнее формула Гулати: максимум = 206 − 0,88 × возраст. В 30 лет это 180 ударов, зона жиросжигания — 108–126; в 50 лет — 162 удара, зона 97–113.' },
      ],
    },
    uz: {
      name: 'Puls zonalari kalkulyatori',
      title: 'Yogʻ yoqish uchun puls kalkulyatori: yosh boʻyicha jadval',
      desc: 'Yoshingizni kiriting — maksimal puls va yogʻ yoqish hamda kardio puls zonalarini oling. Yugurganda va mashqda qanday puls kerak.',
      h1: 'Yosh boʻyicha yogʻ yoqish pulsi: kalkulyator',
      lead: 'Yogʻ yoqish pulsi — maksimal pulsning 60–70 foizi: 30 yoshda daqiqasiga 112–131 urish, 40 yoshda 108–126, 50 yoshda 104–121. Yoshingizni kiriting — kalkulyator zonangizni koʻrsatadi.',
      how: 'Puls zonalari qanday hisoblanadi',
      howText: 'Maksimal pulsni Tanaka formulasi bilan hisoblaymiz: 208 minus yoshning 0,7 qismi. 30 yosh uchun bu daqiqasiga 187 urish. Yogʻ yoqish zonasi — maksimumning 60–70 foizi (yengil yuklama, gaplashish mumkin), kardio zona — 70–85 foizi (nafas ogʻir, lekin 20–40 daqiqa ushlab turish mumkin). 85 foizdan yuqori — yuqori intensivlik zonasi, qisqa intervallar uchun. Formula katta guruhlar uchun oʻrtacha; har kimning maksimumi 10–15 urishga farq qilishi mumkin. Yosh boʻyicha yogʻ yoqish pulsi (daqiqasiga urish, Tanaka formulasi): 20 yosh — maksimum 194, zona 116–136; 30 yosh — 187, zona 112–131; 40 yosh — 180, zona 108–126; 50 yosh — 173, zona 104–121; 60 yosh — 166, zona 100–116. Tekshirilgan: 16.12.2026.',
      faq: [
        { q: 'Yugurganda qanday puls meʼyor hisoblanadi?', a: 'Sogʻlomlashtirish yugurishi uchun — maksimumning 60–80 foizi. 30 yosh uchun bu daqiqasiga taxminan 112–150 urish.' },
        { q: 'Yogʻ yoqish uchun qanday puls kerak?', a: 'Yogʻ yoqish zonasi — maksimal pulsning 60–70 foizi. Lekin yogʻ yuqoriroq zonalarda ham yonadi: natija umumiy kaloriya sarfiga bogʻliq.' },
        { q: 'Maksimal pulsimni qanday bilaman?', a: 'Aniq — faqat shifokordagi yuklama testida. Yosh formulasi 10–15 urish xato bilan moʻljal beradi.' },
        { q: 'Yogʻ yoqish pulsini qanday hisoblash mumkin?', a: '208 dan yoshning 0,7 ga koʻpaytmasini ayiring — bu maksimum. Uni 0,6 ga va 0,7 ga koʻpaytiring. 35 yosh uchun misol: 208 − 24,5 = 183,5; yogʻ yoqish zonasi — daqiqasiga 110–128 urish.' },
        { q: 'Ayollarda yogʻ yoqish pulsi qanday?', a: 'Ayollar uchun Gulati formulasi aniqroq: maksimum = 206 − 0,88 × yosh. 30 yoshda bu 180 urish, yogʻ yoqish zonasi — 108–126; 50 yoshda — 162 urish, zona 97–113.' },
      ],
    },
    cta: { ru: 'Тренер Formada подберёт пульсовую зону под вашу цель и составит программу', uz: 'Formada murabbiyi maqsadingizga mos puls zonasini tanlaydi va dastur tuzadi' },
  },
  {
    slug: 'kalorii-bega', icon: 'run',
    fields: [{ id: 'dist', kind: 'num', min: 0.5, max: 100, value: 5, step: 0.1, label: { ru: 'Дистанция, км', uz: 'Masofa, km' } }, weight],
    out: { ru: ['Сожжёте калорий', 'Калорий на 1 км', 'Время в темпе 6:00 на км'], uz: ['Yoqiladigan kaloriya', '1 km ga kaloriya', '1 km ga 6:00 surʼatda vaqt'] },
    ru: {
      name: 'Калькулятор калорий при беге',
      title: 'Сколько калорий сжигает бег: калькулятор по весу и дистанции',
      desc: 'Введите вес и дистанцию — узнайте, сколько калорий вы сожжёте при беге. Сколько калорий сжигает бег на 5 км, 10 км и за километр.',
      h1: 'Сколько калорий сжигает бег: калькулятор',
      lead: 'Введите вес и дистанцию в километрах. Калькулятор покажет, сколько калорий вы потратите на пробежке и сколько уходит на каждый километр.',
      how: 'Как считаем',
      howText: 'При беге расход — около 1 ккал на килограмм веса на каждый километр, и от скорости он почти не зависит: быстрее бежите — расход в минуту выше, но дистанция короче по времени. Например, при весе 70 кг один километр — около 70 ккал, пять километров — около 350 ккал. Это приблизительная оценка: на подъёме, по песку или против ветра калорий уходит больше. Время считаем при темпе 6:00 на километр (10 км/ч), его можно уточнить в калькуляторе темпа бега.',
      faq: [
        { q: 'Сколько калорий сжигает бег 5 км?', a: 'При весе 70 кг — около 350 ккал, при 60 кг — около 300, при 90 кг — около 450. Формула проста: вес в килограммах умножить на километры.' },
        { q: 'Сколько калорий сжигает бег за час?', a: 'При темпе 6:00 на километр (10 км/ч) человек весом 70 кг пробегает 10 км и тратит около 700 ккал.' },
        { q: 'Бег помогает похудеть?', a: 'Да, но результат решает общий баланс калорий. Пробежка 5 км — это около 350 ккал: меньше, чем в одной порции плова. Лучше всего работает бег плюс небольшой дефицит калорий.' },
      ],
    },
    uz: {
      name: 'Yugurganda kaloriya kalkulyatori',
      title: 'Yugurish necha kaloriya yoqadi: vazn va masofa boʻyicha kalkulyator',
      desc: 'Vazn va masofani kiriting — yugurganda qancha kaloriya yoqishingizni bilib oling. 5 km, 10 km va har kilometrga yugurish necha kaloriya yoqadi.',
      h1: 'Yugurish necha kaloriya yoqadi: kalkulyator',
      lead: 'Vazn va masofani kilometrda kiriting. Kalkulyator yugurishda qancha kaloriya sarflashingizni va har kilometrga qancha ketishini koʻrsatadi.',
      how: 'Qanday hisoblaymiz',
      howText: 'Yugurganda sarf — har kilometrga har kg vaznga taxminan 1 kkal, va u tezlikka deyarli bogʻliq emas: tezroq yugursangiz, daqiqadagi sarf oshadi, lekin masofa qisqa vaqtda tugaydi. Masalan, 70 kg vaznda bir kilometr — taxminan 70 kkal, besh kilometr — taxminan 350 kkal. Bu taxminiy baho: yoqori joyda, qumda yoki shamolga qarshi yugurganda kaloriya koʻproq ketadi. Vaqtni 1 km ga 6:00 surʼatda (10 km/soat) hisoblaymiz, uni yugurish surʼati kalkulyatorida aniqlashtirish mumkin.',
      faq: [
        { q: '5 km yugurish necha kaloriya yoqadi?', a: '70 kg vaznda — taxminan 350 kkal, 60 kg da — taxminan 300, 90 kg da — taxminan 450. Formula oddiy: vazn kilogrammda koʻpaytirilsin kilometrga.' },
        { q: 'Bir soat yugurish necha kaloriya yoqadi?', a: '1 km ga 6:00 surʼatda (10 km/soat) 70 kg vazndagi odam 10 km yuguradi va taxminan 700 kkal sarflaydi.' },
        { q: 'Yugurish ozishga yordam beradimi?', a: 'Ha, lekin natijani umumiy kaloriya balansi hal qiladi. 5 km yugurish — taxminan 350 kkal: bir porsiya oshdan kam. Eng yaxshisi — yugurish va kichik kaloriya kamomadi birga.' },
      ],
    },
    cta: { ru: 'Тренер Formada составит план бега под ваш вес и цель и подскажет, как не сорвать колени', uz: 'Formada murabbiyi vazn va maqsadingizga mos yugurish rejasini tuzadi va tizzalarni asrashni aytadi' },
  },
  {
    slug: 'kalorii-skakalka', icon: 'flame',
    fields: [{ id: 'min', kind: 'num', min: 1, max: 120, value: 15, label: { ru: 'Время, минут', uz: 'Vaqt, daqiqa' } }, weight],
    out: { ru: ['Сожжёте калорий', 'Калорий за 10 минут', 'Прыжков примерно'], uz: ['Yoqiladigan kaloriya', '10 daqiqada kaloriya', 'Taxminan sakrashlar'] },
    ru: {
      name: 'Калькулятор калорий на скакалке',
      title: 'Сколько калорий сжигает скакалка: калькулятор по весу и времени',
      desc: 'Введите вес и время — узнайте, сколько калорий сжигает скакалка. Сколько калорий за 10, 15 и 30 минут прыжков и сколько это прыжков.',
      h1: 'Сколько калорий сжигает скакалка: калькулятор',
      lead: 'Введите вес и время прыжков в минутах. Калькулятор покажет, сколько калорий вы сожжёте, сколько уходит за 10 минут и сколько примерно прыжков получится.',
      how: 'Как считаем',
      howText: 'Скакалка в среднем темпе (около 120 прыжков в минуту) — нагрузка примерно в 12 раз выше покоя (12 MET*). Калории = 12 × вес в кг × время в часах. Например, при весе 70 кг за 10 минут уходит около 140 ккал, за 30 минут — около 420 ккал. Расчёт приблизительный: в медленном темпе калорий меньше, с двойными прыжками — больше. * MET — единица нагрузки: 1 MET — расход в покое.',
      faq: [
        { q: 'Сколько калорий сжигает скакалка за 10 минут?', a: 'При весе 70 кг — около 140 ккал, при 60 кг — около 120, при 90 кг — около 180.' },
        { q: 'Что эффективнее для похудения: скакалка или бег?', a: 'По калориям в минуту скакалка даёт около 14 ккал в минуту при весе 70 кг, бег в темпе 6:00 на километр — около 12 ккал. Разница небольшая; выбирайте то, что можете делать регулярно и без боли в суставах.' },
        { q: 'Сколько прыжков на скакалке в день нужно?', a: 'Для начала — 3 подхода по 1–2 минуты (это 360–720 прыжков), с отдыхом. Постепенно доведите до 10–15 минут суммарно.' },
      ],
    },
    uz: {
      name: 'Sakragich kaloriya kalkulyatori',
      title: 'Sakragich necha kaloriya yoqadi: vazn va vaqt boʻyicha kalkulyator',
      desc: 'Vazn va vaqtni kiriting — sakragich necha kaloriya yoqishini bilib oling. 10, 15 va 30 daqiqa sakrash necha kaloriya yoqadi va necha sakrash boʻladi.',
      h1: 'Sakragich necha kaloriya yoqadi: kalkulyator',
      lead: 'Vazn va sakrash vaqtini daqiqada kiriting. Kalkulyator qancha kaloriya yoqishingizni, 10 daqiqada qancha ketishini va taxminan nechta sakrash boʻlishini koʻrsatadi.',
      how: 'Qanday hisoblaymiz',
      howText: 'Oʻrtacha surʼatdagi sakragich (daqiqasiga taxminan 120 sakrash) — tinch holatdagidan taxminan 12 baravar yuqori yuklama (12 MET*). Kaloriya = 12 × vazn kg × vaqt soatda. Masalan, 70 kg vaznda 10 daqiqada taxminan 140 kkal, 30 daqiqada — taxminan 420 kkal ketadi. Hisob taxminiy: sekin surʼatda kaloriya kam, qoʻsh sakrashlarda koʻproq. * MET — yuklama birligi: 1 MET — tinch holatdagi sarf.',
      faq: [
        { q: 'Sakragich 10 daqiqada necha kaloriya yoqadi?', a: '70 kg vaznda — taxminan 140 kkal, 60 kg da — taxminan 120, 90 kg da — taxminan 180.' },
        { q: 'Ozish uchun nima samaraliroq: sakragich yoki yugurish?', a: 'Daqiqadagi kaloriya boʻyicha 70 kg vaznda sakragich daqiqasiga taxminan 14 kkal, 1 km ga 6:00 surʼatda yugurish — taxminan 12 kkal. Farq kichik; muntazam va boʻgʻimlar ogʻrimasdan qila oladiganingizni tanlang.' },
        { q: 'Kuniga necha marta sakrash kerak?', a: 'Boshlash uchun — 1–2 daqiqalik 3 ta yondashuv (360–720 sakrash), dam olish bilan. Asta-sekin jami 10–15 daqiqagacha yetkazing.' },
      ],
    },
    cta: { ru: 'Тренер Formada составит программу на скакалке для начинающих и посчитает расход', uz: 'Formada murabbiyi boshlovchilar uchun sakragich dasturini tuzadi va sarfni hisoblaydi' },
  },
  {
    slug: 'kalorii-plavaniya', icon: 'droplet',
    fields: [{ id: 'min', kind: 'num', min: 1, max: 240, value: 45, label: { ru: 'Время, минут', uz: 'Vaqt, daqiqa' } }, weight],
    out: { ru: ['Сожжёте калорий', 'Калорий за 10 минут', 'Примерно метров'], uz: ['Yoqiladigan kaloriya', '10 daqiqada kaloriya', 'Taxminan metr'] },
    ru: {
      name: 'Калькулятор калорий при плавании',
      title: 'Сколько калорий сжигает плавание: калькулятор по весу и времени',
      desc: 'Введите вес и время — узнайте, сколько калорий сжигает плавание в бассейне. Сколько калорий за 30, 45 и 60 минут и сколько это метров.',
      h1: 'Сколько калорий сжигает плавание: калькулятор',
      lead: 'Введите вес и время в бассейне в минутах. Калькулятор покажет, сколько калорий вы сожжёте, сколько уходит за 10 минут и сколько примерно метров проплывёте.',
      how: 'Как считаем',
      howText: 'Плавание в спокойном темпе — нагрузка примерно в 6 раз выше покоя (6 MET*). Калории = 6 × вес в кг × время в часах. Например, при весе 70 кг за 45 минут уходит около 315 ккал, за час — около 420 ккал. Для дистанции берём средний темп 2 минуты на 100 метров. Расчёт приблизительный: кроль быстрее брасса и тратит больше, а болтание у бортика — меньше. * MET — единица нагрузки: 1 MET — расход в покое.',
      faq: [
        { q: 'Сколько калорий сжигает плавание за час?', a: 'При весе 70 кг в спокойном темпе — около 420 ккал, при 60 кг — около 360, при 90 кг — около 540.' },
        { q: 'Помогает ли плавание похудеть?', a: 'Да, если не компенсировать нагрузку едой: час плавания — это около 420 ккал, примерно одна порция плова. Лучше всего работает плавание 3 раза в неделю плюс небольшой дефицит калорий.' },
        { q: 'Что лучше для похудения: плавание или бег?', a: 'По калориям в минуту бег тратит чуть больше, но плавание мягче для суставов и спины. Выбирайте то, что сможете делать регулярно.' },
      ],
    },
    uz: {
      name: 'Suzishda kaloriya kalkulyatori',
      title: 'Suzish necha kaloriya yoqadi: vazn va vaqt boʻyicha kalkulyator',
      desc: 'Vazn va vaqtni kiriting — basseynda suzish necha kaloriya yoqishini bilib oling. 30, 45 va 60 daqiqa suzish necha kaloriya yoqadi va necha metr boʻladi.',
      h1: 'Suzish necha kaloriya yoqadi: kalkulyator',
      lead: 'Vazn va basseyndagi vaqtni daqiqada kiriting. Kalkulyator qancha kaloriya yoqishingizni, 10 daqiqada qancha ketishini va taxminan necha metr suzishingizni koʻrsatadi.',
      how: 'Qanday hisoblaymiz',
      howText: 'Sokin surʼatdagi suzish — tinch holatdagidan taxminan 6 baravar yuqori yuklama (6 MET*). Kaloriya = 6 × vazn kg × vaqt soatda. Masalan, 70 kg vaznda 45 daqiqada taxminan 315 kkal, bir soatda — taxminan 420 kkal ketadi. Masofa uchun oʻrtacha surʼat — har 100 metrga 2 daqiqa. Hisob taxminiy: krol brassdan tezroq va koʻproq sarflaydi, bort yonida turib qolish esa kamroq. * MET — yuklama birligi: 1 MET — tinch holatdagi sarf.',
      faq: [
        { q: 'Bir soat suzish necha kaloriya yoqadi?', a: '70 kg vaznda sokin surʼatda — taxminan 420 kkal, 60 kg da — taxminan 360, 90 kg da — taxminan 540.' },
        { q: 'Suzish ozishga yordam beradimi?', a: 'Ha, agar yuklamani ovqat bilan qoplamasangiz: bir soat suzish — taxminan 420 kkal, taxminan bir porsiya osh. Eng yaxshisi — haftasiga 3 marta suzish va kichik kaloriya kamomadi.' },
        { q: 'Ozish uchun nima yaxshiroq: suzish yoki yugurish?', a: 'Daqiqadagi kaloriya boʻyicha yugurish biroz koʻproq sarflaydi, lekin suzish boʻgʻimlar va belga yumshoqroq. Muntazam qila oladiganingizni tanlang.' },
      ],
    },
    cta: { ru: 'Тренер Formada составит план тренировок в бассейне под ваш вес и цель', uz: 'Formada murabbiyi vazn va maqsadingizga mos basseyn mashgʻulotlari rejasini tuzadi' },
  },
  {
    slug: 'kalorii-hodby', icon: 'run',
    fields: [{ id: 'min', kind: 'num', min: 1, max: 480, value: 60, label: { ru: 'Время, минут', uz: 'Vaqt, daqiqa' } }, weight],
    out: { ru: ['Сожжёте калорий', 'Калорий за 10 минут', 'Примерно шагов'], uz: ['Yoqiladigan kaloriya', '10 daqiqada kaloriya', 'Taxminan qadam'] },
    ru: {
      name: 'Калькулятор калорий при ходьбе',
      title: 'Сколько калорий сжигает ходьба: калькулятор по весу и времени',
      desc: 'Введите вес и время — узнайте, сколько калорий сжигает быстрая ходьба. Сколько калорий за 30 и 60 минут прогулки и сколько это шагов.',
      h1: 'Сколько калорий сжигает ходьба: калькулятор',
      lead: 'Введите вес и время ходьбы в минутах. Калькулятор покажет, сколько калорий вы сожжёте, сколько уходит за 10 минут и сколько примерно шагов получится.',
      how: 'Как считаем',
      howText: 'Быстрая ходьба (около 5,5 км/ч) — нагрузка примерно в 4 раза выше покоя (4 MET*). Калории = 4 × вес в кг × время в часах. Например, при весе 70 кг за час уходит около 280 ккал, за 30 минут — около 140 ккал. Шагов берём около 110 в минуту. Расчёт приблизительный: в горку и с рюкзаком калорий больше, прогулочным шагом — меньше. * MET — единица нагрузки: 1 MET — расход в покое.',
      faq: [
        { q: 'Сколько калорий сжигает час ходьбы?', a: 'При весе 70 кг в быстром темпе — около 280 ккал, при 60 кг — около 240, при 90 кг — около 360.' },
        { q: 'Сколько нужно ходить, чтобы похудеть?', a: 'Начните с 30–60 минут быстрой ходьбы в день: это 140–280 ккал для человека весом 70 кг. Результат решает общий баланс калорий, поэтому ходьбу сочетают с небольшим дефицитом в питании.' },
        { q: 'Сколько шагов в час ходьбы?', a: 'В быстром темпе — около 6 000–6 600 шагов в час. Точнее посчитает калькулятор шагов в калории.' },
      ],
    },
    uz: {
      name: 'Yurishda kaloriya kalkulyatori',
      title: 'Piyoda yurish necha kaloriya yoqadi: vazn va vaqt boʻyicha kalkulyator',
      desc: 'Vazn va vaqtni kiriting — tez yurish necha kaloriya yoqishini bilib oling. 30 va 60 daqiqa yurish necha kaloriya yoqadi va necha qadam boʻladi.',
      h1: 'Piyoda yurish necha kaloriya yoqadi: kalkulyator',
      lead: 'Vazn va yurish vaqtini daqiqada kiriting. Kalkulyator qancha kaloriya yoqishingizni, 10 daqiqada qancha ketishini va taxminan necha qadam boʻlishini koʻrsatadi.',
      how: 'Qanday hisoblaymiz',
      howText: 'Tez yurish (soatiga taxminan 5,5 km) — tinch holatdagidan taxminan 4 baravar yuqori yuklama (4 MET*). Kaloriya = 4 × vazn kg × vaqt soatda. Masalan, 70 kg vaznda bir soatda taxminan 280 kkal, 30 daqiqada — taxminan 140 kkal ketadi. Qadamni daqiqasiga taxminan 110 deb olamiz. Hisob taxminiy: yuqoriga va ryukzak bilan kaloriya koʻproq, sayr qadamida kamroq. * MET — yuklama birligi: 1 MET — tinch holatdagi sarf.',
      faq: [
        { q: 'Bir soat yurish necha kaloriya yoqadi?', a: '70 kg vaznda tez surʼatda — taxminan 280 kkal, 60 kg da — taxminan 240, 90 kg da — taxminan 360.' },
        { q: 'Ozish uchun qancha yurish kerak?', a: 'Kuniga 30–60 daqiqa tez yurishdan boshlang: 70 kg vaznli odam uchun bu 140–280 kkal. Natijani umumiy kaloriya balansi hal qiladi, shuning uchun yurishni ovqatdagi kichik kamomad bilan birga qiling.' },
        { q: 'Bir soat yurishda necha qadam boʻladi?', a: 'Tez surʼatda — soatiga taxminan 6 000–6 600 qadam. Aniqrogʻini qadamlarni kaloriyaga aylantirish kalkulyatori hisoblaydi.' },
      ],
    },
    cta: { ru: 'Тренер Formada составит план ходьбы и питания под ваш вес и цель', uz: 'Formada murabbiyi vazn va maqsadingizga mos yurish va ovqatlanish rejasini tuzadi' },
  },
  {
    slug: 'kalorii-velosipeda', icon: 'run',
    fields: [{ id: 'min', kind: 'num', min: 1, max: 480, value: 45, label: { ru: 'Время, минут', uz: 'Vaqt, daqiqa' } }, weight],
    out: { ru: ['Сожжёте калорий', 'Калорий за 10 минут', 'Примерно километров'], uz: ['Yoqiladigan kaloriya', '10 daqiqada kaloriya', 'Taxminan kilometr'] },
    ru: {
      name: 'Калькулятор калорий на велосипеде',
      title: 'Сколько калорий сжигает велосипед: калькулятор по весу и времени',
      desc: 'Введите вес и время — узнайте, сколько калорий сжигает езда на велосипеде. Сколько калорий за 30, 60 минут и сколько это километров.',
      h1: 'Сколько калорий сжигает велосипед: калькулятор',
      lead: 'Введите вес и время поездки в минутах. Калькулятор покажет, сколько калорий вы сожжёте, сколько уходит за 10 минут и сколько примерно километров проедете.',
      how: 'Как считаем',
      howText: 'Езда в умеренном темпе (около 16–19 км/ч) — нагрузка примерно в 8 раз выше покоя (8 MET*). Калории = 8 × вес в кг × время в часах. Например, при весе 70 кг за час уходит около 560 ккал, за 30 минут — около 280 ккал. Для расстояния берём 17 км/ч. Расчёт приблизительный: против ветра и в горку калорий больше, на спуске и по ровной дорожке в прогулочном темпе — меньше. * MET — единица нагрузки: 1 MET — расход в покое.',
      faq: [
        { q: 'Сколько калорий сжигает час на велосипеде?', a: 'При весе 70 кг в умеренном темпе — около 560 ккал, при 60 кг — около 480, при 90 кг — около 720.' },
        { q: 'Сколько калорий сжигает велотренажёр?', a: 'Примерно столько же при том же усилии: умеренная нагрузка на тренажёре — около 500–560 ккал в час при весе 70 кг.' },
        { q: 'Что лучше для похудения: велосипед или бег?', a: 'По калориям в час они близки, но велосипед мягче для колен. Выбирайте то, что сможете делать регулярно.' },
      ],
    },
    uz: {
      name: 'Velosipedda kaloriya kalkulyatori',
      title: 'Velosiped necha kaloriya yoqadi: vazn va vaqt boʻyicha kalkulyator',
      desc: 'Vazn va vaqtni kiriting — velosipedda yurish necha kaloriya yoqishini bilib oling. 30 va 60 daqiqa necha kaloriya yoqadi va necha kilometr boʻladi.',
      h1: 'Velosiped necha kaloriya yoqadi: kalkulyator',
      lead: 'Vazn va yoʻl vaqtini daqiqada kiriting. Kalkulyator qancha kaloriya yoqishingizni, 10 daqiqada qancha ketishini va taxminan necha kilometr yurishingizni koʻrsatadi.',
      how: 'Qanday hisoblaymiz',
      howText: 'Oʻrtacha surʼatda haydash (soatiga taxminan 16–19 km) — tinch holatdagidan taxminan 8 baravar yuqori yuklama (8 MET*). Kaloriya = 8 × vazn kg × vaqt soatda. Masalan, 70 kg vaznda bir soatda taxminan 560 kkal, 30 daqiqada — taxminan 280 kkal ketadi. Masofa uchun soatiga 17 km olamiz. Hisob taxminiy: shamolga qarshi va yuqoriga kaloriya koʻproq, tushishda va sayr surʼatida kamroq. * MET — yuklama birligi: 1 MET — tinch holatdagi sarf.',
      faq: [
        { q: 'Velosipedda bir soat necha kaloriya yoqadi?', a: '70 kg vaznda oʻrtacha surʼatda — taxminan 560 kkal, 60 kg da — taxminan 480, 90 kg da — taxminan 720.' },
        { q: 'Velotrenajor necha kaloriya yoqadi?', a: 'Bir xil kuch bilan taxminan shuncha: trenajorda oʻrtacha yuklama 70 kg vaznda soatiga taxminan 500–560 kkal.' },
        { q: 'Ozish uchun nima yaxshiroq: velosiped yoki yugurish?', a: 'Soatiga kaloriya boʻyicha ular yaqin, lekin velosiped tizzalarga yumshoqroq. Muntazam qila oladiganingizni tanlang.' },
      ],
    },
    cta: { ru: 'Тренер Formada составит план велотренировок под ваш вес и цель', uz: 'Formada murabbiyi vazn va maqsadingizga mos velosiped mashgʻulotlari rejasini tuzadi' },
  },
  {
    slug: 'kalorii-yogi', icon: 'heart',
    fields: [{ id: 'min', kind: 'num', min: 1, max: 480, value: 60, label: { ru: 'Время, минут', uz: 'Vaqt, daqiqa' } }, weight],
    out: { ru: ['Сожжёте калорий', 'Калорий за 10 минут', 'Калорий за час'], uz: ['Yoqiladigan kaloriya', '10 daqiqada kaloriya', 'Bir soatda kaloriya'] },
    ru: {
      "name": "Калькулятор калорий в йоге",
      "title": "Сколько калорий сжигает йога: калькулятор по весу и времени",
      "desc": "Введите вес и время занятия — узнайте, сколько калорий сжигает йога. Сколько уходит за 30, 60 минут и за час.",
      "h1": "Сколько калорий сжигает йога: калькулятор",
      "lead": "Введите вес и длительность занятия в минутах. Калькулятор покажет, сколько калорий вы сожжёте, сколько уходит за 10 минут и за час.",
      "how": "Как считаем",
      "howText": "Спокойная йога (хатха) — нагрузка примерно в 3 раза выше покоя (3 MET*). Калории = 3 × вес в кг × время в часах. Например, при весе 70 кг за час уходит около 210 ккал, за 30 минут — около 105 ккал. Динамичные стили (виньяса, аштанга) дают больше — около 4–5 MET. Расчёт приблизительный. * MET — единица нагрузки: 1 MET — расход в покое.",
      "faq": [
            {
                  "q": "Сколько калорий сжигает час йоги?",
                  "a": "При весе 70 кг в спокойном стиле — около 210 ккал, при 60 кг — около 180, при 90 кг — около 270."
            },
            {
                  "q": "Можно ли похудеть на йоге?",
                  "a": "Йога сжигает меньше калорий, чем бег или плавание, но помогает гибкости, осанке и сну. Для похудения её сочетают с питанием и кардио."
            },
            {
                  "q": "Какая йога сжигает больше калорий?",
                  "a": "Динамичные стили — виньяса и аштанга: примерно 4–5 MET против 3 MET у спокойной хатха-йоги."
            }
      ]
},
    uz: {
      "name": "Yogada kaloriya kalkulyatori",
      "title": "Yoga necha kaloriya yoqadi: vazn va vaqt boʻyicha kalkulyator",
      "desc": "Vazn va mashgʻulot vaqtini kiriting — yoga necha kaloriya yoqishini bilib oling. 30 va 60 daqiqada hamda bir soatda qancha ketadi.",
      "h1": "Yoga necha kaloriya yoqadi: kalkulyator",
      "lead": "Vazn va mashgʻulot davomiyligini daqiqada kiriting. Kalkulyator qancha kaloriya yoqishingizni, 10 daqiqada va bir soatda qancha ketishini koʻrsatadi.",
      "how": "Qanday hisoblaymiz",
      "howText": "Sokin yoga (hatha) — tinch holatdagidan taxminan 3 baravar yuqori yuklama (3 MET*). Kaloriya = 3 × vazn kg × vaqt soatda. Masalan, 70 kg vaznda bir soatda taxminan 210 kkal, 30 daqiqada — taxminan 105 kkal ketadi. Dinamik uslublar (vinyasa, ashtanga) koʻproq beradi — taxminan 4–5 MET. Hisob taxminiy. * MET — yuklama birligi: 1 MET — tinch holatdagi sarf.",
      "faq": [
            {
                  "q": "Yoga bir soatda necha kaloriya yoqadi?",
                  "a": "70 kg vaznda sokin uslubda — taxminan 210 kkal, 60 kg da — taxminan 180, 90 kg da — taxminan 270."
            },
            {
                  "q": "Yoga bilan ozish mumkinmi?",
                  "a": "Yoga yugurish yoki suzishdan kam kaloriya yoqadi, lekin egiluvchanlik, qomat va uyquga yordam beradi. Ozish uchun uni ovqatlanish va kardio bilan birga qilishadi."
            },
            {
                  "q": "Qaysi yoga koʻproq kaloriya yoqadi?",
                  "a": "Dinamik uslublar — vinyasa va ashtanga: taxminan 4–5 MET, sokin hatha-yogada esa 3 MET."
            }
      ]
},
    cta: {
      "ru": "Тренер Formada составит план занятий и питания под ваш вес и цель",
      "uz": "Formada murabbiyi vazn va maqsadingizga mos mashgʻulot va ovqatlanish rejasini tuzadi"
},
  },
  {
    slug: 'kalorii-silovoy', icon: 'barbell',
    fields: [{ id: 'min', kind: 'num', min: 1, max: 480, value: 60, label: { ru: 'Время, минут', uz: 'Vaqt, daqiqa' } }, weight],
    out: { ru: ['Сожжёте калорий', 'Калорий за 10 минут', 'Калорий за час'], uz: ['Yoqiladigan kaloriya', '10 daqiqada kaloriya', 'Bir soatda kaloriya'] },
    ru: {
      "name": "Калькулятор калорий в силовой тренировке",
      "title": "Сколько калорий сжигает силовая тренировка: калькулятор по весу и времени",
      "desc": "Введите вес и время тренировки с железом — узнайте, сколько калорий сжигает силовая тренировка в зале за 30, 60 минут и за час.",
      "h1": "Сколько калорий сжигает силовая тренировка: калькулятор",
      "lead": "Введите вес и длительность силовой тренировки в минутах. Калькулятор покажет, сколько калорий вы сожжёте, сколько уходит за 10 минут и за час.",
      "how": "Как считаем",
      "howText": "Силовая тренировка с обычными паузами между подходами — нагрузка примерно в 3,5 раза выше покоя (3,5 MET*). Калории = 3,5 × вес в кг × время в часах. Например, при весе 70 кг за час уходит около 245 ккал, за 30 минут — около 123 ккал. Круговая тренировка почти без пауз сжигает больше — около 6 MET. Расчёт приблизительный. * MET — единица нагрузки: 1 MET — расход в покое.",
      "faq": [
            {
                  "q": "Сколько калорий сжигает час в зале с железом?",
                  "a": "При весе 70 кг с обычными паузами — около 245 ккал, при 60 кг — около 210, при 90 кг — около 315."
            },
            {
                  "q": "Силовая или кардио — что лучше для похудения?",
                  "a": "Кардио сжигает больше калорий прямо на занятии, а силовая сохраняет мышцы при дефиците калорий. Лучше сочетать оба вида."
            },
            {
                  "q": "Почему на тренажёре показывает больше калорий?",
                  "a": "Браслеты и тренажёры часто завышают расход. Ориентируйтесь на расчёт по MET как на более осторожную оценку."
            }
      ]
},
    uz: {
      "name": "Kuch mashgʻulotida kaloriya kalkulyatori",
      "title": "Kuch mashgʻuloti necha kaloriya yoqadi: vazn va vaqt boʻyicha kalkulyator",
      "desc": "Vazn va temir bilan mashgʻulot vaqtini kiriting — zalda kuch mashgʻuloti 30, 60 daqiqada va bir soatda necha kaloriya yoqishini bilib oling.",
      "h1": "Kuch mashgʻuloti necha kaloriya yoqadi: kalkulyator",
      "lead": "Vazn va kuch mashgʻuloti davomiyligini daqiqada kiriting. Kalkulyator qancha kaloriya yoqishingizni, 10 daqiqada va bir soatda qancha ketishini koʻrsatadi.",
      "how": "Qanday hisoblaymiz",
      "howText": "Yondashuvlar orasida odatiy tanaffuslar bilan kuch mashgʻuloti — tinch holatdagidan taxminan 3,5 baravar yuqori yuklama (3,5 MET*). Kaloriya = 3,5 × vazn kg × vaqt soatda. Masalan, 70 kg vaznda bir soatda taxminan 245 kkal, 30 daqiqada — taxminan 123 kkal ketadi. Deyarli tanaffussiz aylanma mashgʻulot koʻproq yoqadi — taxminan 6 MET. Hisob taxminiy. * MET — yuklama birligi: 1 MET — tinch holatdagi sarf.",
      "faq": [
            {
                  "q": "Zalda temir bilan bir soat necha kaloriya yoqadi?",
                  "a": "70 kg vaznda odatiy tanaffuslar bilan — taxminan 245 kkal, 60 kg da — taxminan 210, 90 kg da — taxminan 315."
            },
            {
                  "q": "Ozish uchun nima yaxshi: kuch yoki kardio?",
                  "a": "Kardio mashgʻulotning oʻzida koʻproq kaloriya yoqadi, kuch mashgʻuloti esa kaloriya tanqisligida mushaklarni saqlaydi. Ikkalasini birga qilgan yaxshi."
            },
            {
                  "q": "Trenajor nega koʻproq kaloriya koʻrsatadi?",
                  "a": "Bilaguzuk va trenajorlar sarfni koʻpincha oshirib koʻrsatadi. MET boʻyicha hisobni ehtiyotkorroq baho deb oling."
            }
      ]
},
    cta: {
      "ru": "Тренер Formada составит силовую программу и питание под ваш вес и цель",
      "uz": "Formada murabbiyi vazn va maqsadingizga mos kuch dasturi va ovqatlanish rejasini tuzadi"
},
  },
];

export const calcBySlug = Object.fromEntries(CALCS.map((c) => [c.slug, c]));
