/** Библиотека упражнений: данные из src/data/exercises/*.json (формат — SCHEMA.md рядом). */
import type { Lang } from './i18n';

export interface ExText {
  name: string; title: string; desc: string; intro: string;
  main: string[]; extra: string[]; steps: string[]; mistakes: string[]; tips: string[];
  sets: string; women: string; variants: { name: string; note: string }[]; faq: { q: string; a: string }[]; h1?: string;
}
export interface Exercise {
  slug: string; group: string; equipment: string; level: 1 | 2 | 3; home: boolean;
  ru: ExText; uz: ExText; similar: string[];
}

const files = import.meta.glob('./data/exercises/*.json', { eager: true, import: 'default' }) as Record<string, Exercise[]>;
export const EXERCISES: Exercise[] = Object.values(files).flat();
export const exBySlug = Object.fromEntries(EXERCISES.map((e) => [e.slug, e]));

/** Группы мышц: порядок в меню, иконка, тексты для страницы группы (под запрос «упражнения на …»). */
export const GROUPS: {
  id: string; icon: string;
  ru: { name: string; h1: string; title: string; desc: string; lead: string };
  uz: { name: string; h1: string; title: string; desc: string; lead: string };
}[] = [
  { id: 'grud', icon: 'barbell',
    ru: { name: 'Грудь', h1: 'Упражнения на грудь', title: 'Упражнения на грудь в зале и дома: техника и программа', desc: 'Лучшие упражнения на грудные мышцы: жим лёжа, разведения, отжимания. Техника, ошибки и сколько подходов делать.', lead: 'Жимы, разведения и отжимания для груди — в зале со штангой и гантелями или дома без железа. В каждом упражнении техника, частые ошибки и схема подходов.' },
    uz: { name: 'Koʻkrak', h1: 'Koʻkrak uchun mashqlar', title: 'Zalda va uyda koʻkrak uchun mashqlar: texnika va dastur', desc: 'Koʻkrak mushaklari uchun eng yaxshi mashqlar: yotib jim, gantel yoyish, otjimaniye. Texnika, xatolar va nechta yondashuv qilish.', lead: 'Koʻkrak uchun jim, yoyish va otjimaniye — zalda shtanga va gantel bilan yoki uyda temirsiz. Har bir mashqda texnika, koʻp uchraydigan xatolar va yondashuvlar sxemasi.' } },
  { id: 'spina', icon: 'stretching',
    ru: { name: 'Спина', h1: 'Упражнения на спину', title: 'Упражнения на спину в зале и дома: тяги и подтягивания', desc: 'Упражнения на широчайшие и всю спину: подтягивания, тяги блока и штанги, гиперэкстензия. Техника без вреда для поясницы.', lead: 'Подтягивания, тяги и упражнения для поясницы. Как делать так, чтобы работала спина, а не руки, и не сорвать поясницу.' },
    uz: { name: 'Orqa', h1: 'Orqa uchun mashqlar', title: 'Zalda va uyda orqa uchun mashqlar: tortishlar va turnik', desc: 'Keng orqa mushaklari va butun orqa uchun mashqlar: turnikda tortilish, blok va shtanga tortishlari, giperekstenziya. Belga zararsiz texnika.', lead: 'Turnikda tortilish, tortishlar va bel uchun mashqlar. Qoʻllar emas, orqa ishlashi va belni shikastlamaslik uchun qanday bajarish kerak.' } },
  { id: 'plechi', icon: 'weight',
    ru: { name: 'Плечи', h1: 'Упражнения на плечи', title: 'Упражнения на плечи: жимы и махи на все три дельты', desc: 'Упражнения на плечи в зале и дома: жим гантелей, махи в стороны, задняя дельта. Техника, ошибки и схема подходов.', lead: 'Жимы и махи для передней, средней и задней дельты. Широкие плечи делают фигуру спортивной — и у мужчин, и у девушек.' },
    uz: { name: 'Yelka', h1: 'Yelka uchun mashqlar: zalda va uyda, 10 ta eng yaxshisi', title: 'Yelka uchun mashqlar: zalda va uyda, 10 ta eng yaxshisi', desc: 'Yelka uchun 10 ta eng yaxshi mashq: uyda va zalda. Gantel jimi, yon tomonga siltash, orqa delta — texnika, xatolar va yondashuvlar sxemasi.', lead: 'Old, oʻrta va orqa delta uchun jim va siltashlar. Keng yelkalar qomatni sportcha qiladi — erkaklarda ham, qizlarda ham.' } },
  { id: 'nogi', icon: 'run',
    ru: { name: 'Ноги', h1: 'Упражнения на ноги', title: 'Упражнения на ноги в зале и дома: приседания, выпады, жим', desc: 'Упражнения на ноги: приседания со штангой, жим ногами, выпады, румынская тяга, икры. Техника без вреда для коленей.', lead: 'Приседания, выпады, жим ногами и тяги. Ноги — самые большие мышцы тела: их тренировка сжигает больше всего калорий.' },
    uz: { name: 'Oyoq', h1: 'Oyoq uchun mashqlar', title: 'Zalda va uyda oyoq uchun mashqlar: oʻtirib-turish, hamla, jim', desc: 'Oyoq uchun mashqlar: shtanga bilan oʻtirib-turish, oyoq jimi, hamlalar, rumincha tortish, boldir. Tizzaga zararsiz texnika.', lead: 'Oʻtirib-turish, hamlalar, oyoq jimi va tortishlar. Oyoq — tanadagi eng katta mushaklar: ularni mashq qilish eng koʻp kaloriya yoqadi.' } },
  { id: 'yagoditsy', icon: 'stretching',
    ru: { name: 'Ягодицы', h1: 'Упражнения на ягодицы', title: 'Упражнения на ягодицы в зале и дома для девушек', desc: 'Лучшие упражнения на ягодицы: ягодичный мост, хип-траст, отведения, выпады, упражнения с резинкой дома. Техника и программа.', lead: 'Ягодичный мост, отведения, выпады и упражнения с резинкой. Как почувствовать ягодицы, а не бёдра и поясницу, — в каждом упражнении.' },
    uz: { name: 'Dumba', h1: 'Dumba uchun mashqlar', title: 'Qizlar uchun zalda va uyda dumba mashqlari', desc: 'Dumba uchun eng yaxshi mashqlar: dumba koʻprigi, xip-trast, oyoqni chetga olish, hamlalar, uyda rezinka bilan mashqlar. Texnika va dastur.', lead: 'Dumba koʻprigi, oyoqni chetga olish, hamlalar va rezinka bilan mashqlar. Son va bel emas, dumbani qanday his qilish — har bir mashqda.' } },
  { id: 'biceps', icon: 'barbell',
    ru: { name: 'Бицепс', h1: 'Упражнения на бицепс', title: 'Упражнения на бицепс со штангой, гантелями и дома', desc: 'Упражнения на бицепс: подъём штанги и гантелей, молотки, скамья Скотта. Как накачать руки без читинга и травм.', lead: 'Подъёмы штанги и гантелей, молотки и упражнения на блоке. Как убрать читинг и заставить работать именно бицепс.' },
    uz: { name: 'Biseps', h1: 'Biseps uchun mashqlar', title: 'Shtanga, gantel bilan va uyda biseps uchun mashqlar', desc: 'Biseps uchun mashqlar: shtanga va gantel koʻtarish, bolgʻacha, Skott skameykasi. Qoʻlni aldovsiz va jarohatsiz qanday kattalashtirish.', lead: 'Shtanga va gantel koʻtarish, bolgʻacha va blokdagi mashqlar. Aldovni olib tashlab, aynan bisepsni qanday ishlatish.' } },
  { id: 'triceps', icon: 'barbell',
    ru: { name: 'Трицепс', h1: 'Упражнения на трицепс', title: 'Упражнения на трицепс в зале и дома: жимы и разгибания', desc: 'Упражнения на трицепс: французский жим, разгибания на блоке, отжимания на брусьях и от скамьи. Техника и ошибки.', lead: 'Трицепс — две трети объёма руки. Французский жим, разгибания на блоке, брусья и отжимания для дома.' },
    uz: { name: 'Triseps', h1: 'Triseps uchun mashqlar', title: 'Zalda va uyda triseps uchun mashqlar: jim va yozishlar', desc: 'Triseps uchun mashqlar: fransuzcha jim, blokda yozish, brusda va skameykadan otjimaniye. Texnika va xatolar.', lead: 'Triseps — qoʻl hajmining uchdan ikki qismi. Fransuzcha jim, blokda yozish, brus va uy uchun otjimaniyelar.' } },
  { id: 'press', icon: 'flame',
    ru: { name: 'Пресс', h1: 'Упражнения на пресс', title: 'Упражнения на пресс дома и в зале: как накачать кубики', desc: 'Упражнения на пресс: скручивания, планка, подъём ног, ролик. Как накачать пресс и почему живот уходит через питание.', lead: 'Скручивания, планка, подъёмы ног и ролик. Честно о главном: пресс укрепляет мышцы, а жир на животе уходит через дефицит калорий.' },
    uz: { name: 'Press', h1: 'Press uchun mashqlar', title: 'Uyda va zalda press uchun mashqlar: kubiklarni qanday chiqarish', desc: 'Press uchun mashqlar: buralish, planka, oyoq koʻtarish, rolik. Pressni qanday kuchaytirish va qorin nega ovqatlanish orqali ketadi.', lead: 'Buralish, planka, oyoq koʻtarish va rolik. Asosiysi haqida rostini aytamiz: press mushakni mustahkamlaydi, qorindagi yogʻ esa kaloriya kamomadi orqali ketadi.' } },
  { id: 'kardio', icon: 'run',
    ru: { name: 'Кардио', h1: 'Кардио-упражнения для похудения', title: 'Кардио для похудения дома и в зале: берпи, скакалка, табата', desc: 'Кардио-упражнения для похудения: берпи, скакалка, интервальный бег, гребля, табата дома. Сколько делать и как не бросить.', lead: 'Берпи, скакалка, интервалы и тренажёры. Кардио помогает тратить больше калорий, но худеют всё равно через питание.' },
    uz: { name: 'Kardio', h1: 'Ozish uchun kardio mashqlar', title: 'Uyda va zalda ozish uchun kardio: berpi, arqon, tabata', desc: 'Ozish uchun kardio mashqlar: berpi, arqon sakrash, intervalli yugurish, eshkak, uyda tabata. Qancha qilish va tashlamaslik.', lead: 'Berpi, arqon sakrash, intervallar va trenajyorlar. Kardio koʻproq kaloriya sarflashga yordam beradi, lekin baribir ovqatlanish orqali ozishadi.' } },
];
export const groupById = Object.fromEntries(GROUPS.map((g) => [g.id, g]));

export const EQUIP: Record<string, Record<Lang, string>> = {
  shtanga: { ru: 'Штанга', uz: 'Shtanga' }, ganteli: { ru: 'Гантели', uz: 'Gantel' }, trenazher: { ru: 'Тренажёр', uz: 'Trenajyor' },
  blok: { ru: 'Блок, кроссовер', uz: 'Blok, krossover' }, 'ves-tela': { ru: 'Свой вес', uz: 'Oʻz vazni' }, giri: { ru: 'Гиря', uz: 'Girya' },
  rezinka: { ru: 'Резинка', uz: 'Rezinka' }, turnik: { ru: 'Турник, брусья', uz: 'Turnik, brus' }, skamya: { ru: 'Скамья', uz: 'Skameyka' }, kardio: { ru: 'Кардиотренажёр', uz: 'Kardio trenajyor' },
};
export const LEVEL: Record<Lang, string[]> = { ru: ['', 'Новичок', 'Средний', 'Опытный'], uz: ['', 'Yangi boshlovchi', 'Oʻrta', 'Tajribali'] };
