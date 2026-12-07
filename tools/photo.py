"""Фото для статей и постов Formada: искать новые, не повторяться.

  python3 -I tools/photo.py find "Javokhir Sindarov" [--n 12]   — свободные фото на Wikimedia Commons (CC BY / BY-SA / CC0 / PD),
                                                                  ≥1000 px; уже использованные помечены «БЫЛО».
  python3 -I tools/photo.py get "File:….jpg" <slug>               — скачать в public/images/zhurnal/<slug>.jpg (+ -800.jpg),
                                                                  напечатать автора, лицензию и ссылку для frontmatter/подписи.
  python3 -I tools/photo.py use <файл> --where <slug или id поста> — проверить и записать в учёт. Код 2 = это фото уже было
                                                                  за последние 10 дней — бери другое.
  python3 -I tools/photo.py recent                                 — что использовали за 10 дней.

Учёт: Портал/Канал/фото-учёт.json (по содержимому файла, так что переименование не обманет).
"""
import hashlib, json, pathlib, re, subprocess, sys, time, urllib.parse, urllib.request
from datetime import datetime, timedelta

ROOT = pathlib.Path(__file__).resolve().parents[1]
LOG = ROOT.parent / "Канал" / "фото-учёт.json"
DAYS = 10
UA = {"User-Agent": "FormadaPhotoTool/1.0 (formada.uz)"}
OK_LIC = re.compile(r"^(CC BY(-SA)? [0-9.]+|CC0|Public domain|PD)", re.I)


def load():
    return json.loads(LOG.read_text()) if LOG.exists() else []


def save(rows):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    LOG.write_text(json.dumps(rows, ensure_ascii=False, indent=1))


def sha(p):
    return hashlib.sha1(pathlib.Path(p).read_bytes()).hexdigest()


def recent_rows(rows):
    since = (datetime.now() - timedelta(days=DAYS)).isoformat()
    return [r for r in rows if r["at"] >= since]


def api(params):
    q = urllib.parse.urlencode({"format": "json", **params})
    with urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?" + q, headers=UA), timeout=30) as r:
        return json.load(r)


def strip(html):
    return re.sub(r"<[^>]+>", "", html or "").strip()


def find(query, n):
    used = {r.get("source") for r in load()}
    d = api({"action": "query", "generator": "search", "gsrsearch": f"filetype:bitmap {query}", "gsrnamespace": 6, "gsrlimit": 50,
             "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": 1600})
    pages = sorted((d.get("query") or {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
    shown = 0
    for p in pages:
        ii = (p.get("imageinfo") or [{}])[0]
        m = ii.get("extmetadata", {})
        lic = strip(m.get("LicenseShortName", {}).get("value"))
        if not OK_LIC.match(lic) or ii.get("width", 0) < 1000:
            continue
        page = ii.get("descriptionurl")
        mark = "БЫЛО  " if page in used else ""
        date = strip(m.get("DateTimeOriginal", {}).get("value"))[:10]
        print(f"{mark}{p['title']}\n   {ii['width']}×{ii['height']} · {lic} · {strip(m.get('Artist', {}).get('value'))[:60]} · {date}\n   {strip(m.get('ImageDescription', {}).get('value'))[:140]}")
        shown += 1
        if shown >= n:
            break
    if not shown:
        print("Ничего подходящего. Попробуй другой запрос (латиницей, имя + событие/год) или карточку без фото: channel_card.mjs - …")


def get(title, slug):
    d = api({"action": "query", "titles": title, "prop": "imageinfo", "iiprop": "url|extmetadata", "iiurlwidth": 1600})
    p = next(iter(d["query"]["pages"].values()))
    ii = p["imageinfo"][0]
    m = ii["extmetadata"]
    out = ROOT / "public/images/zhurnal" / f"{slug}.jpg"
    tmp = out.with_suffix(".src")
    with urllib.request.urlopen(urllib.request.Request(ii.get("thumburl") or ii["url"], headers=UA), timeout=60) as r:
        tmp.write_bytes(r.read())
    ff = str(pathlib.Path.home() / ".local/bin/ffmpeg")
    subprocess.run([ff, "-loglevel", "error", "-y", "-i", str(tmp), "-vf", "scale='min(1600,iw)':-2", "-q:v", "3", str(out)], check=True)
    subprocess.run([ff, "-loglevel", "error", "-y", "-i", str(out), "-vf", "scale=800:-2", "-q:v", "4", str(out.with_name(f"{slug}-800.jpg"))], check=True)
    tmp.unlink()
    lic = strip(m.get("LicenseShortName", {}).get("value"))
    print(json.dumps({"src": f"/images/zhurnal/{slug}.jpg", "author": strip(m.get("Artist", {}).get("value")), "url": ii["descriptionurl"],
                      "license": lic, "licenseUrl": strip(m.get("LicenseUrl", {}).get("value")) or "https://creativecommons.org/licenses/",
                      "source": "Wikimedia Commons"}, ensure_ascii=False, indent=1))
    rows = load()
    for r in rows:
        if r.get("sha") == sha(out):
            r["source"] = ii["descriptionurl"]
    save(rows)
    print(f"Скачано: {out}. Перед публикацией: python3 -I tools/photo.py use {out} --where {slug}")


def use(path, where, source=None):
    rows = load()
    h = sha(path)
    for r in recent_rows(rows):
        if r["sha"] == h and r["where"] != where:
            print(f"СТОП: это фото уже было {r['at'][:16]} в «{r['where']}». Найди другое: python3 -I tools/photo.py find \"…\"")
            sys.exit(2)
    rows.append({"sha": h, "file": str(path), "where": where, "at": datetime.now().isoformat(timespec="minutes"), "source": source})
    save(rows)
    print("ок, записано")


def main(a):
    if not a:
        print(__doc__); return
    cmd = a[0]
    if cmd == "find":
        n = int(a[a.index("--n") + 1]) if "--n" in a else 12
        find(a[1], n)
    elif cmd == "get":
        get(a[1], a[2])
    elif cmd == "use":
        use(a[1], a[a.index("--where") + 1])
    elif cmd == "recent":
        for r in recent_rows(load()):
            print(r["at"], r["where"], pathlib.Path(r["file"]).name)
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
