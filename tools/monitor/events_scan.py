"""Ищейка событий: новые анонсы на Afisha.uz (спорт) и PlayOn (турниры), которых ещё нет в афише Formada.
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
    today = dt.datetime.now(TZ).strftime("%Y-%m-%d")
    OUT.mkdir(parents=True, exist_ok=True)
    lines = [f"# Новые события для афиши — {today}", "", f"Найдено новых ссылок: {len(found)}. Каждое проверить по странице (дата, время, место, цена) и только потом добавить в src/data/events.json.", ""]
    lines += [f"- [{f['source']}] {f['title']} — {f['url']}" for f in found] or ["- новых нет"]
    if errors:
        lines += ["", "## Не загрузились", ""] + [f"- {e}" for e in errors]
    (OUT / f"{today} новые события.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    SEEN.write_text(json.dumps(sorted(seen | {f["url"] for f in found})[-3000:]))
    print(f"новых: {len(found)}, ошибок: {len(errors)}")
    for f in found[:15]:
        print(f"  [{f['source']}] {f['title'][:90]}")

if __name__ == "__main__":
    main()
