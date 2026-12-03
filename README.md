# Formada — сайт (каркас v1.0, 03.12.2026)

Справочник о питании и тренировках в Ташкенте (ru + uz) → кнопка в бота @uglyduck_game.
Стек: Astro (статические HTML-страницы) · позже Cloudflare (хостинг) · Supabase (данные) · GitHub (код, ночная сборка).

## Запуск
- Смотреть локально: в приложении Claude — превью «formada» (порт 4327), или `npx astro dev --port 4327`.
- Собрать сайт: `npx astro build` → папка `dist/`.
- Node лежит в `~/.local/bin` (brew нет).

## Где что
| Путь | Что |
|---|---|
| `src/data/dishes.json` | Блюда: ккал/БЖУ на 100 г, варианты, порции. Сейчас 11 блюд из базы бота (миграция `20261124000002_seed.sql`). |
| `src/data/districts.json` | 12 районов Ташкента, ru/uz. |
| `src/data/gyms.json` | Залы. Сейчас один демо-зал (`"demo": true`): виден только в режиме разработки, в сборку не попадает. |
| `src/i18n.ts` | Все тексты ru/uz, ссылка в бота с меткой (`?start=f_dish_plov`), формат цен. |
| `src/layouts/Base.astro` | Заголовок, description, canonical, hreflang ru/uz-Latn/x-default, Open Graph, JSON-LD. |
| `src/pages/[lang]/kaloriya/` | Таблица блюд и страница блюда (ответ сверху, БЖУ, порции, FAQ, похожие блюда). |
| `src/pages/[lang]/kalkulyator/kalorii.astro` | Калькулятор нормы (Миффлин — Сан Жеор, дефицит 15%, белок 1,6 г/кг). |
| `src/pages/[lang]/zallar/`, `zal/` | Районы и карточка зала (ExerciseGym). |

## Правила (из скилла fitness-platform)
- Адреса навсегда: `/ru/…`, `/uz/…`, слеш в конце. Переезд страницы — только постоянный редирект.
- Страница района индексируется и попадает в sitemap, только когда в ней 3+ проверенных зала (`MIN_GYMS`). До этого — `noindex`.
- В карточке зала только подтверждённые поля: цена с валютой и форматом, источник и дата проверки. Неизвестное — «уточняйте у клуба».
- Разметка совпадает с тем, что видно на странице.

## Дальше
1. Домен formada.uz → DNS в Cloudflare → выкладка (только после «да»).
2. Схема `portal` в Supabase, импорт залов через Firecrawl.
3. Блюда из базы бота автоматически (сейчас скопированы вручную).
4. Search Console + Яндекс Вебмастер.

## Журнал
- Статьи: `src/content/articles/<ru|uz>/<slug>.md`. Рубрики: news, menu, engineer, story, compare.
- Всё новое пишется с `draft: true`: видно только в превью, в сборку не попадает.
- Одобрить: `tools/approve.sh <slug>`. Залы: `python3 -I tools/import_gyms.py import/*.json`.

## Выкладка (с 03.12.2026)
- Сайт: https://formada.uz — GitHub Pages, репозиторий islamgalievaza/formada-site, ветка gh-pages.
- Выложить изменения: `tools/deploy.sh` (собирает и отправляет; ключ из ~/.github_key не печатается).
- DNS у Billur: A @ → 185.199.108–111.153, CNAME www → islamgalievaza.github.io.
- Ночная автосборка: `tools/ci/deploy.yml.disabled` — включить, когда у токена будет право workflow.
