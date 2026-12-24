"""Ищейка событий: новые анонсы на Afisha.uz (спорт), PlayOn (турниры) и во всех источниках event_sources.json, которых ещё нет в афише Formada.
Запуск: python3 -I tools/monitor/events_scan.py → Портал/Мониторинг/<дата> новые события.md
Только находит ссылки; детали события проверяются по странице перед добавлением в src/data/events.json.
"""
import json, re, html, urllib.request, datetime as dt, pathlib
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = (lambda p: p if (p / "cloud").is_dir() or not pathlib.Path("/home/user/formada-portal").is_dir() else pathlib.Path("/home/user/formada-portal"))(HERE.parents[2]) / "Мониторинг"
SEEN = HERE / "events_seen.json"
UA = "Mozilla/5.0 (FormadaMonitor; editorial research)"
TZ = dt.timezone(dt.timedelta(hours=5))
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=25).read().decode("utf-8", "replace")

def afisha():
    t = get("https://www.afisha.uz/ru/sport")
    for path in dict.fromkeys(re.findall(r'href="(?:https://www\.afisha\.uz)?(/ru/sport/(20\d\d)/(\d\d)/(\d\d)/[^"#?]+)"', t)):
        p, y, m, d = path
        yield {"url": "https://www.afisha.uz" + p, "published": f"{y}-{m}-{d}", "source": "Afisha.uz"}

def playon():
    t = get("https://playon.uz/tournaments")
    for p in dict.fromkeys(re.findall(r'href="(/tournaments/[a-z0-9]+)"', t)):
        yield {"url": "https://playon.uz" + p, "published": None, "source": "PlayOn"}

# 24.12.2026: радар по всему Узбекистану. Список источников — event_sources.json: [{name, kind: "tg"|"page", url, sport, city, words?}]
SOURCES = HERE / "event_sources.json"
MON = r"(?:январ|феврал|март|апрел|ма[йя]|июн|июл|август|сентябр|октябр|ноябр|декабр|yanvar|fevral|mart|aprel|may|iyun|iyul|avgust|sentabr|sentyabr|oktabr|oktyabr|noyabr|dekabr)"
DATE = re.compile(rf"\b\d{{1,2}}\s*[-–—]?\s*(?:\d{{1,2}}\s*)?-?\s*{MON}|\b\d{{1,2}}\.\d{{1,2}}(?:\.20\d\d)?\b", re.I)
WORDS = re.compile(r"турнир|чемпионат|кубок|первенств|забег|марафон|матч|соревнован|открыт\w+ трениров|регистрац|сбор участник|заезд|turnir|chempionat|kubog|musobaqa|yugurish|marafon|oʻyin|o['‘’`]yin|roʻyxat|ro['‘’`]yxat|tournament|championship|marathon", re.I)
strip = lambda h: re.sub(r"[ \t]+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<br\s*/?>", "\n", h)))).strip()

def telegram(src):
    """Публичная лента t.me/s/<канал>: посты за 10 дней, где есть и дата, и слово про событие."""
    t = get("https://t.me/s/" + src["url"].rstrip("/").split("/")[-1])
    edge = (dt.datetime.now(TZ) - dt.timedelta(days=10)).date().isoformat()
    for b in t.split('tgme_widget_message_wrap')[1:]:
        link = re.search(r'data-post="([^"]+)"', b); when = re.search(r'<time datetime="(\d{4}-\d\d-\d\d)', b)
        body = re.search(r'tgme_widget_message_text[^>]*>(.*?)</div>', b, re.S)
        if not (link and when and body) or when.group(1) < edge: continue
        txt = strip(body.group(1))
        if DATE.search(txt) and WORDS.search(txt):
            yield {"url": "https://t.me/" + link.group(1), "published": when.group(1), "source": src["name"], "title": " ".join(txt.split())[:220]}

def page(src):
    """Страница-календарь: новые ссылки, подходящие под шаблон src["links"]."""
    t = get(src["url"]); base = re.match(r"https?://[^/]+", src["url"]).group(0)
    for u, a in dict.fromkeys(re.findall(r'<a[^>]+href="([^"#]+)"[^>]*>(.*?)</a>', t, re.S)):
        u = html.unescape(u)
        if not re.search(src["links"], u): continue
        u = u if u.startswith("http") else base + "/" + u.lstrip("/")
        yield {"url": u, "published": None, "source": src["name"], "title": " ".join(strip(a).split())[:220]}

def watched():
    """Все источники из списка, по 8 сразу; сбой одного не мешает остальным."""
    from concurrent.futures import ThreadPoolExecutor
    src = json.loads(SOURCES.read_text(encoding="utf-8")) if SOURCES.exists() else []
    def one(x):
        try: return x, list({"tg": telegram, "page": page}[x["kind"]](x)), None
        except Exception as e: return x, [], str(e)[:120]
    with ThreadPoolExecutor(8) as ex: return list(ex.map(one, src))

def seasons():
    """Сезонный календарь: что идёт сейчас и что начнётся в ближайшие 45 дней, сколько событий у нас уже есть."""
    ev = json.loads((ROOT / "src/data/events.json").read_text(encoding="utf-8"))
    now = dt.datetime.now(TZ).date(); soon = now + dt.timedelta(days=45)
    for s in json.loads((HERE / "seasons.json").read_text(encoding="utf-8")):
        on = now.month in s["months"]
        if not (on or soon.month in s["months"]): continue
        n = sum(e["type"] in s["types"] and (e.get("end_date") or e["date"]) >= now.isoformat() for e in ev)
        yield f"- {'СЕЙЧАС' if on else 'СКОРО'}: {s['sport']} — событий в афише {n}, страница: {s['page'] or 'НЕТ'}; проверить: {s['check']}"

def title(url):
    try:
        t = get(url)
        m = re.search(r'<meta property="og:title" content="([^"]+)"', t) or re.search(r"<title>(.*?)</title>", t, re.S)
        return html.unescape(m.group(1)).strip()[:140] if m else ""
    except Exception as e:
        return f"(не загрузилась: {e})"

def main():
    known = {e["source_url"] for e in json.loads((ROOT / "src/data/events.json").read_text())} | \
            {e.get("reg_url") for e in json.loads((ROOT / "src/data/events.json").read_text()) if e.get("reg_url")}
    seen = set(json.loads(SEEN.read_text())) if SEEN.exists() else set()
    found, errors = [], []
    for fn in (afisha, playon):
        try:
            for it in fn():
                u = it["url"]
                if u in known or u.replace("www.", "") in known or u in seen:
                    continue
                if it["published"] and it["published"] < (dt.date.today() - dt.timedelta(days=45)).isoformat():
                    continue   # старые анонсы
                it["title"] = title(u)
                found.append(it)
        except Exception as e:
            errors.append(f"{fn.__name__}: {e}")
    for src, its, err in watched():
        if err: errors.append(f"{src['name']} ({src['url']}): {err}")
        for it in its:
            if it["url"] in known or it["url"] in seen or any(f["url"] == it["url"] for f in found): continue
            it["title"] = (f"[{src.get('city') or 'Узбекистан'} · {src.get('sport') or 'спорт'}] " + (it["title"] or title(it["url"])))
            found.append(it)
    today = dt.datetime.now(TZ).strftime("%Y-%m-%d")
    OUT.mkdir(parents=True, exist_ok=True)
    lines = [f"# Новые события для афиши — {today}", "", f"Найдено новых ссылок: {len(found)}. Каждое проверить по странице (дата, время, место, цена) и только потом добавить в src/data/events.json.", ""]
    lines += [f"- [{f['source']}] {f['title']} — {f['url']}" for f in found] or ["- новых нет"]
    lines += ["", "## Сезон: что поднять на главную", ""] + list(seasons())
    if errors:
        lines += ["", "## Не загрузились", ""] + [f"- {e}" for e in errors]
    (OUT / f"{today} новые события.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    SEEN.write_text(json.dumps(sorted(seen | {f["url"] for f in found})[-3000:]))
    print(f"новых: {len(found)}, ошибок: {len(errors)}")
    for f in found[:15]:
        print(f"  [{f['source']}] {f['title'][:90]}")

if __name__ == "__main__":
    main()
