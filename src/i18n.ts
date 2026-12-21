export const LANGS = ['ru', 'uz'] as const;
export type Lang = (typeof LANGS)[number];
export const langPaths = () => LANGS.map((lang) => ({ params: { lang } }));

/** 03.12.2026: тренер в Telegram пока скрыт с сайта (решение Азамата). Включить — true. */
export const BOT_ON = false;
/** Входящие редакции: личные сообщения канала Formada.uz — контакты Азамата не светятся. */
export const INBOX = 'https://t.me/formada_uzb?direct';
export const CHANNEL = 'https://t.me/formada_uzb';
export const BOT = 'Formada_app';
/** Ссылка в бота с меткой страницы: видно, какая страница привела человека. */
export const botLink = (tag: string) =>
  `https://t.me/${BOT}?start=${('f_' + tag).replace(/[^A-Za-z0-9_-]/g, '_').slice(0, 64)}`;

/** /ru/kaloriya/plov/ */
export const href = (lang: Lang, ...parts: string[]) => '/' + [lang, ...parts.filter(Boolean)].join('/') + '/';

export const fmt = (lang: Lang, n: number) => new Intl.NumberFormat('ru-RU').format(n);
export const som = (lang: Lang, n: number) => `${fmt(lang, n)} ${lang === 'uz' ? 'soʻm' : 'сум'}`;

export const CHECKED = '2026-12-03';

export const t = {
  ru: {
    langName: 'Русский',
    nav: { afisha: 'Афиша', mag: 'Журнал', kcal: 'Калории', calc: 'Калькулятор', gyms: 'Залы' },
    tagline: 'Formada — портал о спорте и здоровье Узбекистана',
    coach: 'Тренер — Formada',
    footer: 'Афиша, результаты наших спортсменов, залы и калории нашей еды. Калории считаем по обычному домашнему рецепту — у каждого повара порция своя.',
    cta: {
      dish: 'Сфоткай тарелку — тренер Formada посчитает калории за тебя',
      calc: 'Получить план питания под эту цифру в Telegram',
      gym: 'Хочешь ходить в зал и не бросить? Тренер Formada напомнит и составит программу',
      btn: 'Открыть в Telegram',
      article: 'Formada — тренер в Telegram: считает калории по фото, ведёт тренировки и напоминает, когда ты пропал',
    },
    per100: 'на 100 г', kcal: 'ккал', p: 'Белки', f: 'Жиры', c: 'Углеводы', g: 'г',
    portion: 'Порция', variant: 'Вариант', inPortion: 'в порции',
    source: 'Источник: база блюд Formada, оценка по типичной рецептуре. Проверено',
    related: 'Другие блюда',
    crumbs: { home: 'Formada', kcal: 'Калории блюд', gyms: 'Залы' },
    gymTypes: { gym: 'Тренажёрный зал', group: 'Групповые занятия', pool: 'Бассейн', yoga: 'Йога', pilates: 'Пилатес', boxing: 'Бокс', crossfit: 'Кроссфит', martial: 'Единоборства', dance: 'Танцы', stretching: 'Стретчинг', tennis: 'Настольный теннис', padel: 'Падел', horse: 'Конный спорт', ice: 'Каток', outdoor: 'Площадка', kids: 'Для детей', spa: 'СПА', other: 'Спорт' } as Record<string, string>,
    priceKinds: { single: 'Разовое посещение', trial: 'Пробная тренировка', month: 'Абонемент на месяц', month_day: 'Месяц, дневной (до 16–17 ч)', student_month: 'Месяц, студенческий', women_month: 'Месяц, для женщин', '3m': 'Абонемент на 3 месяца', '2m': 'Абонемент на 2 месяца', '6m': 'Абонемент на 6 месяцев', year: 'Абонемент на год', pack: 'Пакет посещений', trainer: 'Персональный тренер, месяц', other: 'Тариф' } as Record<string, string>,
  },
  uz: {
    langName: 'Oʻzbekcha',
    nav: { afisha: 'Afisha', mag: 'Jurnal', kcal: 'Taomlar kaloriyasi', calc: 'Kalkulyator', gyms: 'Toshkent zallari' },
    tagline: 'Formada — Oʻzbekiston sporti va salomatligi portali',
    coach: 'Murabbiy — Formada',
    footer: 'Afisha, sportchilarimiz natijalari, zallar va taomlarimiz kaloriyasi. Kaloriyani odatiy uy retsepti boʻyicha hisoblaymiz.',
    cta: {
      dish: 'Likopchani suratga ol — Formada murabbiyi kaloriyani oʻzi hisoblaydi',
      calc: 'Shu raqamga mos ovqatlanish rejasini Telegramda ol',
      gym: 'Zalga borishni tashlamaslik kerakmi? Formada murabbiyi eslatadi va dastur tuzadi',
      btn: 'Telegramda ochish',
      article: 'Formada — Telegramdagi murabbiy: suratdan kaloriyani hisoblaydi, mashgʻulotlarni yuritadi va yoʻqolib qolsangiz eslatadi',
    },
    per100: '100 g da', kcal: 'kkal', p: 'Oqsil', f: 'Yogʻ', c: 'Uglevod', g: 'g',
    portion: 'Porsiya', variant: 'Turi', inPortion: 'porsiyada',
    source: 'Manba: Formada taomlar bazasi, odatiy retsept boʻyicha baho. Tekshirilgan sana',
    related: 'Boshqa taomlar',
    crumbs: { home: 'Formada', kcal: 'Taomlar kaloriyasi', gyms: 'Zallar' },
    gymTypes: { gym: 'Trenajyor zali', group: 'Guruh mashgʻulotlari', pool: 'Basseyn', yoga: 'Yoga', pilates: 'Pilates', boxing: 'Boks', crossfit: 'Krossfit', martial: 'Yakkakurash', dance: 'Raqs', stretching: 'Streching', tennis: 'Stol tennisi', padel: 'Padel', horse: 'Ot sporti', ice: 'Muz maydoni', outdoor: 'Maydoncha', kids: 'Bolalar uchun', spa: 'SPA', other: 'Sport' } as Record<string, string>,
    priceKinds: { single: 'Bir martalik tashrif', trial: 'Sinov mashgʻuloti', month: 'Oylik abonement', month_day: 'Oylik, kunduzgi (16–17 gacha)', student_month: 'Oylik, talabalar uchun', women_month: 'Oylik, ayollar uchun', '3m': '3 oylik abonement', '2m': '2 oylik abonement', '6m': '6 oylik abonement', year: 'Yillik abonement', pack: 'Tashriflar paketi', trainer: 'Shaxsiy murabbiy, oylik', other: 'Tarif' } as Record<string, string>,
  },
};

export const date = (lang: Lang, iso: string) =>
  new Date(iso + 'T00:00:00').toLocaleDateString(lang === 'uz' ? 'uz-Latn-UZ' : 'ru-RU', { day: 'numeric', month: 'long', year: 'numeric' });
