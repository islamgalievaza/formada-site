"""Публикация Formada в Instagram (@formada.uz) и на страницу Facebook «Formada» через официальный API Meta.
Токен — вечный токен системного пользователя formada-radar из ~/.meta_formada_key (не печатается).

Запуск:
  python3 -I tools/meta_publish.py reel  <видео.mp4> <подпись.txt> [--ig] [--fb] [--id <метка>] [--cover <обложка.png|jpg>]
  Обложка Reels обязательна (решение Азамата 07.12): channel_card.mjs <фото> <выход> --reel --title … 
  python3 -I tools/meta_publish.py photo <картинка.jpg|png> <подпись.txt> [--ig] [--fb] [--id <метка>]
  --collab user1,user2   — соавторы Instagram (Collab, до 3 аккаунтов, без @): поле collaborators контейнера (Reels и фото ленты),
                           и @упоминания строкой в конце подписи Instagram (если их там ещё нет). В Facebook не уходит.
                           Аккаунты — только из Портал/Соцсети/Аккаунты спортсменов v1.0.json. Приглашённый принимает соавторство сам.
  --dry-run              — ничего не отправлять, показать, что ушло бы (поля без токена).
Без --ig/--fb публикует только в Instagram (Facebook с 09.12 не ведём, --fb — только по явной просьбе). Что уже вышло, пишется в Портал/Соцсети/Опубликовано.json
по метке (--id, иначе имя файла) — второй раз то же самое не уйдёт.
Instagram берёт картинку только по публичной ссылке, поэтому photo в Instagram — через страницу Facebook (картинка
сначала грузится туда скрытно, ссылка на неё отдаётся Instagram).
"""
import calendar, json, re, sys, time, uuid, pathlib, urllib.request, urllib.parse, urllib.error

V = "v21.0"
G = f"https://graph.facebook.com/{V}"
PAGE = "1600218636500645"
IG = "17841456304296375"
TOKEN = (pathlib.Path.home() / ".meta_formada_key").read_text().strip()
ROOT = (lambda p: p if (p / "cloud").is_dir() or not pathlib.Path("/home/user/formada-portal").is_dir() else pathlib.Path("/home/user/formada-portal"))(pathlib.Path(__file__).resolve().parents[2])  # Портал/
LOG = ROOT / "Соцсети" / "Опубликовано.json"


USAGE = {}   # последний x-app-usage от Meta (% часового лимита приложения)
LIMIT_CODES = ("(#4)", "(#17)", "(#32)", "(#613)", '"code":4,', '"code":17,', '"code":32,', '"code":613,')


class MetaLimit(SystemExit):
    """15.12: Meta (#4) Application request limit — дальше в этот запуск к Meta не ходим, контейнеры не плодим."""


def req(url, data=None, headers=None, method=None):
    r = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    try:
        resp = urllib.request.urlopen(r, timeout=300)
        if resp.headers.get("x-app-usage"):
            USAGE.update(json.loads(resp.headers["x-app-usage"]))
        return json.load(resp)
    except urllib.error.HTTPError as e:
        body = e.read().decode()[:500]
        if any(c in body.replace(" ", "") or c in body for c in LIMIT_CODES) or "request limit" in body.lower():
            raise MetaLimit(f"ЛИМИТ META: {body[:200]} — пропускаю Instagram до следующего запуска, заявку не трогать")
        raise SystemExit(f"Ошибка Meta: {body}")


def guard():
    """15.12: перед выкладкой — один дешёвый запрос, смотрим расход часового лимита приложения (x-app-usage).
    >= 75% — не начинаем: загрузка ролика с ожиданием съедает 20–40 запросов, а на остальное (радар, комментарии) не хватит."""
    get("me", {"fields": "id"})
    used = max(USAGE.get("call_count", 0), USAGE.get("total_time", 0), USAGE.get("total_cputime", 0))
    if used >= 75:
        raise MetaLimit(f"ЛИМИТ META: часовой лимит приложения израсходован на {used}% — пропускаю Instagram до следующего запуска")


def post(path, fields, token=TOKEN):
    fields = {**fields, "access_token": token}
    return req(f"{G}/{path}", urllib.parse.urlencode(fields).encode())


def get(path, fields, token=TOKEN):
    return req(f"{G}/{path}?" + urllib.parse.urlencode({**fields, "access_token": token}))


def multipart(url, fields, fname, data, ctype):
    b = uuid.uuid4().hex
    body = b""
    for k, v in fields.items():
        body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
    body += f'--{b}\r\nContent-Disposition: form-data; name="source"; filename="{fname}"\r\nContent-Type: {ctype}\r\n\r\n'.encode()
    body += data + f"\r\n--{b}--\r\n".encode()
    return req(url, body, {"Content-Type": f"multipart/form-data; boundary={b}"})


def page_token():
    return get(PAGE, {"fields": "access_token"})["access_token"]


def ig_wait(cid):
    # 15.12: раньше опрос каждые 5 с до 90 раз (до 180 запросов на попытку с запасным путём) — это и съедало лимит Meta (#4).
    # Теперь: 20 с первая пауза, потом каждые 20 с, максимум 30 опросов (10 мин).
    time.sleep(20)
    for _ in range(30):
        s = get(cid, {"fields": "status_code,status"})
        if s.get("status_code") == "FINISHED":
            return
        if s.get("status_code") in ("ERROR", "EXPIRED"):
            raise SystemExit(f"Instagram не принял файл: {s.get('status')}")
        time.sleep(20)
    raise SystemExit("Instagram слишком долго обрабатывает файл")


class IgUnsure(SystemExit):
    """28.12: на media_publish пришла ошибка, и узнать у Instagram, вышел ли пост, не удалось. Повторно НЕ выкладывать."""


PENDING = lambda info: None   # main() подставляет запись «публикация начата» в Опубликовано.json (info=None — снять отметку)


def ig_find(caption, since):
    """Наш пост с такой же подписью, вышедший не раньше since (unix) → {"id", "permalink"} или None."""
    norm = lambda t: " ".join((t or "").split())[:150]
    for m in get(f"{IG}/media", {"fields": "id,permalink,timestamp,caption", "limit": 10}).get("data", []):
        at = calendar.timegm(time.strptime(m["timestamp"][:19], "%Y-%m-%dT%H:%M:%S"))
        if at >= since - 60 and norm(m.get("caption")) == norm(caption):
            return m
    return None


def ig_outcome(cid, caption, since, tries=4):
    """Что стало с контейнером: ("вышел", ссылка) | ("нет", статус) | ("неясно", причина).
    «нет» — только если Instagram все разы ответил, что контейнер не опубликован и поста в ленте нет."""
    why = ""
    for i in range(tries):
        if i:
            time.sleep(15)
        try:
            m = ig_find(caption, since)
            if m:
                print(f"ig_media_id: {m['id']}")
                return "вышел", m.get("permalink") or f"ig_media_id:{m['id']}"
            st = get(cid, {"fields": "status_code"}).get("status_code")
            why = f"контейнер {st}" if st == "PUBLISHED" or not st else ""
            if st in ("ERROR", "EXPIRED"):
                return "нет", st
        except MetaLimit as e:
            return "неясно", str(e)[:120]
        except (Exception, SystemExit) as e:
            why = str(e)[:120]
    return ("неясно", why) if why else ("нет", "FINISHED")


def ig_publish(cid, caption, since=None):
    """Публикует готовый контейнер ровно один раз.
    28.12: Meta ответила «code 2, retry later», а ролик вышел; повтор дал дубль (Эсанов). Теперь после любой ошибки сначала
    спрашиваем Instagram. Повтор — только того же контейнера и только если поста точно нет."""
    if since is None:
        since = time.time()
        PENDING({"cid": cid, "since": int(since), "caption": caption})
    for attempt in (1, 2):
        try:
            mid = post(f"{IG}/media_publish", {"creation_id": cid})["id"]
        except (Exception, SystemExit) as e:
            print(f"instagram: ответ на публикацию — {str(e)[:160]}; проверяю, вышел ли пост")
            state, info = ig_outcome(cid, caption, since)
            if state == "вышел":
                print("instagram: пост вышел, несмотря на ошибку — повтор не нужен")
                return info
            if state == "нет" and info == "FINISHED" and attempt == 1 and not isinstance(e, MetaLimit):
                print("instagram: поста точно нет — публикую тот же контейнер ещё раз")
                continue
            if state == "нет" and info != "FINISHED":
                PENDING(None)
                raise SystemExit(f"Instagram не опубликовал: контейнер {info}")
            raise IgUnsure(f"IG НЕ ПОДТВЕРЖДЁН: {info}. В этот запуск НЕ повторять: отметка сохранена, следующий запуск сам проверит и доделает")
        # 15.12: ролик вышел, а запрос ссылки упал на лимите — запуск считал «не вышло» и выложил дубль (surxon-98).
        # После успешного media_publish пост считается вышедшим при любой ошибке; id медиа печатаем для comments.py first.
        print(f"ig_media_id: {mid}")
        try:
            return get(mid, {"fields": "permalink"}).get("permalink") or f"ig_media_id:{mid}"
        except (Exception, SystemExit):
            return f"ig_media_id:{mid}"


def ig_resume(p):
    """Прошлый запуск начал публикацию и не узнал итог. Ссылка — если вышел или доделали; None — выкладывать заново."""
    print("instagram: прошлый запуск не подтвердил публикацию — сначала проверяю её")
    state, info = ig_outcome(p["cid"], p["caption"], p["since"], tries=2)
    if state == "вышел":
        return info
    if state == "неясно":
        raise IgUnsure(f"IG НЕ ПОДТВЕРЖДЁН: {info}. Ничего не выкладываю, проверю в следующий запуск")
    if info == "FINISHED":
        return ig_publish(p["cid"], p["caption"], p["since"])
    PENDING(None)
    return None


def ig_finish(cid, caption):
    ig_wait(cid)
    return ig_publish(cid, caption)


def media_url(video):
    """Публичная ссылка на ролик для Instagram: коммит с одним файлом в ветку media публичного репозитория formada-site
    (сайт эту ветку не собирает), ссылка raw.githubusercontent.com. Ветка перезаписывается каждый раз —
    файл нужен, только пока Instagram его качает (ig_finish ждёт FINISHED)."""
    import subprocess
    site = pathlib.Path(__file__).resolve().parents[1]
    key = pathlib.Path.home() / ".github_key"
    url = ("https://github.com/islamgalievaza/formada-site.git" if pathlib.Path("/home/user/formada-site/.git").is_dir() or not key.exists()
           else f"https://x-access-token:{key.read_text().strip()}@github.com/islamgalievaza/formada-site.git")
    name = f"reel-{uuid.uuid4().hex[:10]}.mp4"
    video = pathlib.Path(video)
    if video.stat().st_size > 95_000_000:   # 12.12: GitHub не принимает файлы >100 МБ; Instagram всё равно пережимает до ~4 Мбит/с
        import tempfile
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)], capture_output=True, text=True).stdout.strip() or 60)
        kbps = min(8000, int(88_000_000 * 8 / 1000 / dur) - 160)
        small = pathlib.Path(tempfile.gettempdir()) / f"ig-{video.stem}.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-c:v", "libx264", "-preset", "medium", "-b:v", f"{kbps}k", "-maxrate", f"{kbps}k",
                        "-bufsize", f"{2*kbps}k", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(small)], check=True)
        video = small
    g = lambda *a, inp=None: subprocess.run(["git", *a], cwd=site, input=inp, capture_output=True, text=True, check=True).stdout.strip()
    blob = g("hash-object", "-w", str(video))
    tree = g("mktree", inp=f"100644 blob {blob}\t{name}\n")
    commit = g("-c", "user.name=formada", "-c", "user.email=formada@users.noreply.github.com", "commit-tree", tree, "-m", "media: ролик для Instagram")
    r = subprocess.run(["git", "push", "-q", "-f", url, f"{commit}:refs/heads/media"], cwd=site, capture_output=True, text=True)
    if r.returncode: raise SystemExit("ветка media не отправилась: " + r.stderr.replace(url, "***")[-200:])
    return f"https://raw.githubusercontent.com/islamgalievaza/formada-site/media/{name}"


def duration(video):
    import subprocess
    try:
        return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
                                    capture_output=True, text=True).stdout.strip() or 0)
    except Exception:
        return 0


def collab_args(argv):
    """--collab a,b,c → ["a","b","c"]: без @, только допустимые имена Instagram, не больше 3 (лимит API)."""
    if "--collab" not in argv:
        return []
    raw = argv[argv.index("--collab") + 1] if argv.index("--collab") + 1 < len(argv) else ""
    names = [u.strip().lstrip("@") for u in raw.split(",") if u.strip().lstrip("@")]
    bad = [u for u in names if not re.fullmatch(r"[A-Za-z0-9._]{1,30}", u)]
    if bad:
        raise SystemExit(f"--collab: неверные имена {bad}")
    names = list(dict.fromkeys(names))
    if len(names) > 3:
        print(f"--collab: Instagram берёт до 3 соавторов — оставляю {names[:3]}, без {names[3:]}")
    return names[:3]


def with_mentions(caption, names):
    """@упоминания соавторов — последней строкой подписи Instagram, если их ещё нет в тексте."""
    miss = [u for u in names if f"@{u.lower()}" not in caption.lower()]
    return caption + ("\n\n" + " ".join("@" + u for u in miss) if miss else "")


def ig_reel(video, caption, cover=None, collab=None):
    f = {"media_type": "REELS", "upload_type": "resumable", "caption": caption, "share_to_feed": "true"}
    if collab:  # 09.12: соавторы (Instagram Collab) — список имён JSON-строкой, до 3; только Feed-фото, Reels, карусели
        f["collaborators"] = json.dumps(collab)
    if cover:  # Instagram берёт обложку только по ссылке: грузим её скрытым фото на страницу и отдаём ссылку
        f["cover_url"] = fb_photo(cover, "", published=False)[1]
    guard()
    if duration(video) > 40:
        # 15.12: ролики с 12.12 — 1,5–3 мин; прямая загрузка на таких всегда падает (ProcessingFailedError, см. 08.12)
        # и тратила лишний контейнер + опросы. Длинные сразу по ссылке.
        f.pop("upload_type"); f["video_url"] = media_url(video)
        return ig_finish(post(f"{IG}/media", f)["id"], caption)
    c = post(f"{IG}/media", f)
    data = video.read_bytes()
    try:
        req(c["uri"], data, {"Authorization": f"OAuth {TOKEN}", "offset": "0", "file_size": str(len(data)), "Content-Type": "application/octet-stream"}, "POST")
    except SystemExit as e:  # 08.12: Meta отвечает ProcessingFailedError, хотя файл принят (статус FINISHED) — решает статус контейнера
        if "ProcessingFailedError" not in str(e):
            raise
        print("instagram: загрузка ответила ProcessingFailedError — проверяю статус контейнера")
    try:
        return ig_finish(c["id"], caption)
    except (MetaLimit, IgUnsure):   # 28.12: итог публикации неизвестен — грузить по ссылке нельзя, будет дубль
        raise
    except SystemExit as e:
        # 08.12: прямая загрузка обрабатывает видео синхронно и рвётся через ~30 с — ролики длиннее ~45 с не проходили.
        # По ссылке Instagram качает и обрабатывает сам, без этого лимита (проверено: оба ролика про Синдарова вышли).
        print(f"instagram: прямая загрузка не прошла ({str(e)[:80]}) — гружу по ссылке")
        f.pop("upload_type"); f["video_url"] = media_url(video)
        return ig_finish(post(f"{IG}/media", f)["id"], caption)


def ig_photo(url, caption, collab=None):
    c = post(f"{IG}/media", {"image_url": url, "caption": caption, **({"collaborators": json.dumps(collab)} if collab else {})})
    return ig_finish(c["id"], caption)


def fb_video(video, caption, cover=None):
    r = multipart(f"https://graph-video.facebook.com/{V}/{PAGE}/videos",
                  {"description": caption, "access_token": page_token()}, video.name, video.read_bytes(), "video/mp4")
    if cover:  # обложка видео на странице: отдельным запросом к /thumbnails
        ct = "image/png" if cover.suffix.lower() == ".png" else "image/jpeg"
        try:
            multipart(f"{G}/{r['id']}/thumbnails", {"is_preferred": "true", "access_token": page_token()}, cover.name, cover.read_bytes(), ct)
        except SystemExit as e:
            print("fb: обложку не принял —", e)
    return f"https://www.facebook.com/{r['id']}"


def fb_photo(img, caption, published=True):
    ct = "image/png" if img.suffix.lower() == ".png" else "image/jpeg"
    r = multipart(f"{G}/{PAGE}/photos",
                  {"caption": caption, "published": "true" if published else "false", "access_token": page_token()},
                  img.name, img.read_bytes(), ct)
    pid = r["id"]
    url = get(pid, {"fields": "images"}, page_token())["images"][0]["source"]
    return f"https://www.facebook.com/{r.get('post_id', pid)}", url


def main():
    kind, src, cap = sys.argv[1], pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3]).read_text(encoding="utf-8").strip()
    where = [w for w in ("ig", "fb") if f"--{w}" in sys.argv] or ["ig"]   # с 09.12 Facebook не ведём: по умолчанию только Instagram
    key = sys.argv[sys.argv.index("--id") + 1] if "--id" in sys.argv else src.stem
    cover = pathlib.Path(sys.argv[sys.argv.index("--cover") + 1]) if "--cover" in sys.argv else None
    if kind == "reel" and not cover:
        print("ВНИМАНИЕ: ролик без обложки (--cover) — Азамат просил обложку у каждого Reels")
    collab = collab_args(sys.argv)
    ig_cap = with_mentions(cap, collab) if collab else cap
    if "--dry-run" in sys.argv:
        print(json.dumps({"вид": kind, "файл": str(src), "куда": where, "метка": key, "обложка": str(cover) if cover else None,
                          "instagram": {"caption": ig_cap, **({"collaborators": json.dumps(collab)} if collab else {})},
                          "facebook": {"description": cap}}, ensure_ascii=False, indent=1))
        return
    log = json.loads(LOG.read_text()) if LOG.exists() else {}
    done = log.setdefault(key, {})

    def pending(info):
        done.pop("ig_pending", None)
        if info:
            done["ig_pending"] = info
        LOG.write_text(json.dumps(log, ensure_ascii=False, indent=1))
    global PENDING
    PENDING = pending
    for w in where:
        if w in done:
            print(f"{w}: уже вышло — {done[w]}")
            continue
        old = ig_resume(done["ig_pending"]) if w == "ig" and done.get("ig_pending") else None
        if old:
            done[w] = old
        elif kind == "reel":
            done[w] = ig_reel(src, ig_cap, cover, collab) if w == "ig" else fb_video(src, cap, cover)
        elif kind == "photo":
            if w == "fb":
                done[w] = fb_photo(src, cap)[0]
            else:
                _, url = fb_photo(src, "", published=False)
                done[w] = ig_photo(url, ig_cap, collab)
        else:
            raise SystemExit("вид: reel или photo")
        if w == "ig":
            done.pop("ig_pending", None)
        done[f"{w}_time"] = time.strftime("%Y-%m-%d %H:%M")
        if w == "ig" and collab:
            done["ig_collab"] = collab
        LOG.write_text(json.dumps(log, ensure_ascii=False, indent=1))
        print(f"{w}: {done[w]}")


if __name__ == "__main__":
    main()
