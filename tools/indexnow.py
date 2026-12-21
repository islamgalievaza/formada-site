"""Сообщить Яндексу и Bing (IndexNow) об адресах сайта после выкладки. Гугл IndexNow не берёт — ему хватает sitemap в Search Console.
Запуск: python3 tools/indexnow.py [--all]  — по умолчанию шлёт страницы, изменённые в последнем коммите + главные; --all — весь sitemap.
Срабатывает только если formada.uz уже открывается (иначе поисковик не сможет проверить ключ)."""
import json, re, sys, subprocess, pathlib, urllib.request
ROOT = pathlib.Path(__file__).resolve().parents[1]
key = re.search(r"INDEXNOW_KEY = '([0-9a-f]+)'", (ROOT / "src/analytics.ts").read_text()).group(1)
try:
    urllib.request.urlopen(f"https://formada.uz/{key}.txt", timeout=15).read()
except Exception as e:
    # локальный DNS мог закешировать старый ответ — проверяем напрямую через сервер GitHub Pages
    ok = subprocess.run(["curl", "-sf", "--resolve", "formada.uz:443:185.199.108.153", f"https://formada.uz/{key}.txt"], capture_output=True).returncode == 0
    if not ok:
        sys.exit(f"formada.uz пока не открывается ({e.__class__.__name__}) — IndexNow пропущен")
urls = [u for f in sorted((ROOT / "dist").glob("sitemap-*.xml")) if f.name != "sitemap-index.xml" for u in re.findall(r"<loc>([^<]+)</loc>", f.read_text())]
if "--all" not in sys.argv:
    changed = subprocess.run(["git", "diff", "--name-only", "HEAD~1"], cwd=ROOT, capture_output=True, text=True).stdout
    slugs = re.findall(r"articles/(?:ru|uz)/([a-z0-9-]+)\.md", changed)
    keep = ("/ru/", "/uz/", "/ru/afisha/", "/ru/zhurnal/")
    urls = [u for u in urls if u.replace("https://formada.uz", "") in keep or any(s in u for s in slugs)]
body = json.dumps({"host": "formada.uz", "key": key, "keyLocation": f"https://formada.uz/{key}.txt", "urlList": urls[:10000]}).encode()
r = urllib.request.urlopen(urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"}), timeout=30)
print("IndexNow:", r.status, len(urls), "адресов")
# 21.12: Яндекс напрямую — общий узел пересылает с задержкой, а Яндекс для нас второй поисковик
try:
    ry = urllib.request.urlopen(urllib.request.Request("https://yandex.com/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"}), timeout=30)
    print("IndexNow Яндекс:", ry.status)
except Exception as e:
    print("IndexNow Яндекс: ошибка", e)
