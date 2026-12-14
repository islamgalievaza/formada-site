// 14.12.2026: подборки «вид спорта в Ташкенте» для /zallar/<slug>/
/** Виды спорта в Ташкенте: slug страницы → типы из gyms.json */
export const SPORTS: Record<string, { types: string[]; ru: string; uz: string; h1ru: string; h1uz: string; what: string }> = {
  yoga: { types: ['yoga'], ru: 'Йога', uz: 'Yoga', h1ru: 'Йога-студии Ташкента', h1uz: 'Toshkentdagi yoga studiyalari', what: 'йогой' },
  'stretching-pilates': { types: ['stretching', 'pilates'], ru: 'Стретчинг и пилатес', uz: 'Streching va pilates', h1ru: 'Стретчинг и пилатес в Ташкенте', h1uz: 'Toshkentda streching va pilates', what: 'стретчингом и пилатесом' },
  edinoborstva: { types: ['martial', 'boxing'], ru: 'Единоборства', uz: 'Yakkakurash', h1ru: 'Секции единоборств и бокса в Ташкенте', h1uz: 'Toshkentda yakkakurash va boks seksiyalari', what: 'единоборствами' },
  tancy: { types: ['dance'], ru: 'Танцы', uz: 'Raqs', h1ru: 'Танцевальные студии Ташкента', h1uz: 'Toshkentdagi raqs studiyalari', what: 'танцами' },
  krossfit: { types: ['crossfit'], ru: 'Кроссфит', uz: 'Krossfit', h1ru: 'Кроссфит и функциональные тренировки в Ташкенте', h1uz: 'Toshkentda krossfit', what: 'кроссфитом' },
  tennis: { types: ['tennis'], ru: 'Настольный теннис', uz: 'Stol tennisi', h1ru: 'Настольный теннис в Ташкенте', h1uz: 'Toshkentda stol tennisi', what: 'настольным теннисом' },
  padel: { types: ['padel'], ru: 'Падел', uz: 'Padel', h1ru: 'Падел-корты Ташкента', h1uz: 'Toshkentdagi padel kortlari', what: 'паделом' },
  'konnyy-sport': { types: ['horse'], ru: 'Конный спорт', uz: 'Ot sporti', h1ru: 'Конные клубы Ташкента', h1uz: 'Toshkentdagi ot sporti klublari', what: 'конным спортом' },
  katok: { types: ['ice'], ru: 'Каток', uz: 'Muz maydoni', h1ru: 'Катки Ташкента', h1uz: 'Toshkentdagi muz maydonlari', what: 'катанием' },
  'na-ulice': { types: ['outdoor'], ru: 'Площадки на улице', uz: 'Ochiq maydonchalar', h1ru: 'Спортплощадки и корты на открытом воздухе в Ташкенте', h1uz: 'Toshkentdagi ochiq sport maydonchalari', what: 'спортом на улице' },
};
