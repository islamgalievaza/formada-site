"""Публикация в Telegram-канал Formada.uz (t.me/formada_uzb) через бота-админа.
Запуск: python3 -I tools/channel_post.py "<очередь.json>" [--only id1,id2] [--dry] [--edit — заменить вышедшие посты с полем "edit": message_id]
Каждый пост: {"id", "text" (HTML Telegram), "photo": путь к картинке или null, "pin": true/false}.
Видео (23.12): "youtube": ссылка на официальное видео — играет плеером в посте, вместо картинки; "video_key": ключ из Канал/tools/video.py (ig:… | tg:…) — файл скачается в момент выхода.
Свой ролик (29.12): "video": путь к mp4 от папки портала (до 48 МБ) и "size": [ширина, высота, секунды] — играет в канале.
Альбом (29.12): "photos": [2–10 путей] вместо "photo" — фото уходят одним постом, текст под ними. "vid": фото | три фото | карточки | заголовок — вид картинки, по нему novosti.py следит за чередованием.
Опрос (23.12): "poll": {"q": вопрос, "options": [2–10 ответов], "correct": номер с нуля и "explain" — только у викторины}. Рядом с "text" — опрос уходит ответом под пост; без "text" — отдельным постом.
Звук (23.12): всё уходит тихо; "loud": true — со звуком, не больше 3 в день; "rubric": "срочно" — всегда со звуком; с 23 до 8 — тихо.
С 07.12 (v1.2, Азамат: «нужно как раньше с картинками», образец — пост про змеиное мясо) пост БЕЗ картинки не уходит:
нет photo — скрипт берёт фото статьи по ссылке в посте и делает карточку «фото + заголовок»; фото нет — ошибка, текст не шлём.
Отправленные id пишутся в Канал/Отправлено.json — повторно не уходят. Ключ берётся из ~/.formada_tg_key и не печатается.
"""
import json, sys, pathlib, uuid, urllib.request
CHAT = "-1006084378685"
ROOT = (lambda p: p if (p / "cloud").is_dir() or not pathlib.Path("/home/user/formada-portal").is_dir() else pathlib.Path("/home/user/formada-portal"))(pathlib.Path(__file__).resolve().parents[2])          # Портал/
SENT = ROOT / "Канал" / "Отправлено.json"
TOKEN = (pathlib.Path.home() / ".formada_tg_key").read_text().strip()
API = f"https://api.telegram.org/bot{TOKEN}/"

import re
def utm(text, pid):
    """Ссылки formada.uz/… в тексте → ссылки с меткой канала: в Метрике видно, какой пост привёл человека."""
    def rep(m):
        path = m.group(1) or "/"
        return f'<a href="https://formada.uz{path}?utm_source=telegram&utm_medium=channel&utm_campaign={pid}">formada.uz{m.group(1) or ""}</a>'
    return re.sub(r'(?<![/"\w.])formada\.uz(/[\w\-/]*)?', rep, text)

def call(method, fields, file=None, field="photo"):
    if file:
        b = uuid.uuid4().hex; body = b""
        for k, v in fields.items():
            body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
        body += f'--{b}\r\nContent-Disposition: form-data; name="{field}"; filename="{"v.mp4" if field == "video" else "p.png"}"\r\nContent-Type: {"video/mp4" if field == "video" else "image/png"}\r\n\r\n'.encode() + file + f"\r\n--{b}--\r\n".encode()
        req = urllib.request.Request(API + method, data=body, headers={"Content-Type": f"multipart/form-data; boundary={b}"})
    else:
        req = urllib.request.Request(API + method, data=json.dumps(fields).encode(), headers={"Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=180 if field == "video" else 60))
    if not r.get("ok"):
        raise SystemExit(f"{method}: {r.get('description')}")
    return r["result"]

def album(fields, files):
    """Несколько фото одним постом (sendMediaGroup). Подпись — у первого: так Telegram показывает её под всем альбомом. Возвращает список сообщений."""
    if not 2 <= len(files) <= 10: raise SystemExit(f"в альбоме {len(files)} фото — можно от 2 до 10")
    media = [{"type": "photo", "media": f"attach://p{i}", **({"caption": fields["caption"], "parse_mode": "HTML"} if i == 0 else {})} for i in range(len(files))]
    b = uuid.uuid4().hex; body = b""
    for k, v in {"chat_id": fields["chat_id"], "disable_notification": fields["disable_notification"], "media": json.dumps(media, ensure_ascii=False)}.items():
        body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
    for i, data in enumerate(files):
        ext, mime = ("png", "image/png") if data[:4] == b"\x89PNG" else ("jpg", "image/jpeg")
        body += f'--{b}\r\nContent-Disposition: form-data; name="p{i}"; filename="p{i}.{ext}"\r\nContent-Type: {mime}\r\n\r\n'.encode() + data + b"\r\n"
    req = urllib.request.Request(API + "sendMediaGroup", data=body + f"--{b}--\r\n".encode(), headers={"Content-Type": f"multipart/form-data; boundary={b}"})
    r = json.load(urllib.request.urlopen(req, timeout=180))
    if not r.get("ok"): raise SystemExit(f"sendMediaGroup: {r.get('description')}")
    return r["result"]

def strip(t):
    return re.sub(r"<[^>]+>", "", t).replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").strip()

def front(md, key):
    m = re.search(rf"^{key}:\s*\"?(.*?)\"?\s*$", md, re.M)
    return m.group(1) if m else ""

def ensure_photo(p):
    """Нет картинки → карточка в стиле «фото + заголовок» из фото статьи, на которую ведёт пост.
    Фото нет и у статьи → пост НЕ отправляем (голым текстом не выходит, правило 07.12)."""
    if p.get("photo"):
        return p["photo"]
    heads = [strip(h) for h in re.findall(r"<b>(.*?)</b>", p["text"], re.S)]
    title = (heads or [strip(p["text"]).split("\n")[0]])[0][:60]
    m = re.search(r"formada\.uz/(ru|uz)/zhurnal/([\w-]+)", p["text"])
    md = ROOT / "formada-site/src/content/articles" / (m.group(1) if m else "ru") / f"{m.group(2) if m else '-'}.md"
    text = md.read_text(encoding="utf-8") if md.exists() else ""
    src = front(text, "  src")
    pic = ROOT / "formada-site/public" / src.lstrip("/") if src else None
    if not pic or not pic.exists():
        raise SystemExit(f"{p['id']}: нет картинки и нет фото статьи — пост не отправлен. Найди фото (photo.py) и сделай карточку --title.")
    credit = "Фото: " + ", ".join(x for x in (front(text, "  author"), front(text, "  license")) if x)
    rel = f"Канал/картинки/{p['id']} авто v1.0.png"
    import subprocess
    cmd = ["node", str(ROOT / "formada-site/tools/channel_card.mjs"), str(pic), str(ROOT / rel), "--title", title, "--credit", credit]
    if front(text, "kicker"): cmd += ["--kicker", front(text, "kicker")]
    r = subprocess.run(cmd, cwd=ROOT / "formada-site", capture_output=True, text=True)
    if r.returncode != 0 or not (ROOT / rel).exists():
        raise SystemExit(f"{p['id']}: карточку сделать не вышло — пост не отправлен ({r.stderr.strip()[:200]})")
    print("карточка из фото статьи:", rel)
    return rel

def quiet(p, sent):
    """Тихо или со звуком (Азамат 23.12): звук — у срочного и 3 главных постов дня, ночью звука нет."""
    import datetime as D
    tz = D.timezone(D.timedelta(hours=5)); now = D.datetime.now(tz)
    if not 8 <= now.hour < 23: return True
    if p.get("rubric") == "срочно": return False
    n = sum(1 for s in sent.values() if isinstance(s, dict) and s.get("loud") and D.datetime.fromtimestamp(s["date"], tz).date() == now.date())
    return not (p.get("loud") and n < 3)

def send_poll(p, silent, reply=None):
    q = p["poll"]; f = {"chat_id": CHAT, "question": q["q"], "options": [{"text": o} for o in q["options"]], "is_anonymous": True, "disable_notification": silent}
    if q.get("correct") is not None: f.update(type="quiz", correct_option_id=q["correct"], explanation=q.get("explain", ""))
    if reply: f["reply_parameters"] = {"message_id": reply, "allow_sending_without_reply": True}
    return call("sendPoll", f)

def video_file(key):
    import subprocess, tempfile
    out = pathlib.Path(tempfile.mkdtemp()) / "v.mp4"
    r = subprocess.run([sys.executable, "-I", str(ROOT / "Канал/tools/video.py"), "get", key, str(out)], capture_output=True, text=True)
    if r.returncode or not out.exists(): raise SystemExit(f"видео {key} не скачалось: {(r.stderr or r.stdout).strip()[-200:]}")
    return out.read_bytes()

def main():
    queue = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    only = set(sys.argv[sys.argv.index("--only") + 1].split(",")) if "--only" in sys.argv else None
    dry = "--dry" in sys.argv
    sent = json.loads(SENT.read_text()) if SENT.exists() else {}
    for p in queue:
        if p.get("edit") and "--edit" in sys.argv:   # заменить картинку и текст уже вышедшего поста
            if only and p["id"] not in only: continue
            if dry: print("DRY edit", p["id"], "→", p["edit"]); continue
            media = {"type": "photo", "media": "attach://pic", "caption": utm(p["text"], p["id"]), "parse_mode": "HTML"}
            call("editMessageMedia", {"chat_id": CHAT, "message_id": p["edit"], "media": json.dumps(media, ensure_ascii=False)}, (ROOT / p["photo"]).read_bytes(), field="pic")
            print("заменено", p["id"], "→ t.me/formada_uzb/" + str(p["edit"])); continue
        if (only and p["id"] not in only) or p["id"] in sent:
            continue
        if dry:
            print("DRY", p["id"], len(p.get("text", ""))); continue
        still = quiet(p, sent); mark = {"rubric": p.get("rubric"), **({"vid": p["vid"]} if p.get("vid") else {}), **({} if still else {"loud": True})}
        if p.get("poll") and not p.get("text"):   # опрос отдельным постом
            msg = send_poll(p, still)
            sent[p["id"]] = {"message_id": msg["message_id"], "date": msg["date"], "poll_id": msg["message_id"], **mark}
            SENT.write_text(json.dumps(sent, ensure_ascii=False, indent=1))
            print("отправлено", p["id"], "→ t.me/formada_uzb/" + str(msg["message_id"])); continue
        cap = utm(p["text"], p["id"])
        if len(strip(cap)) > 1024:
            raise SystemExit(f"{p['id']}: текст {len(strip(cap))} знаков — в подпись к картинке влезает 1024, сократи пост")
        if p.get("youtube"):
            msg = call("sendMessage", {"chat_id": CHAT, "text": cap, "parse_mode": "HTML", "disable_notification": still, "link_preview_options": {"url": p["youtube"], "prefer_large_media": True, "show_above_text": True}})
        elif p.get("video_key"):
            msg = call("sendVideo", {"chat_id": CHAT, "caption": cap, "parse_mode": "HTML", "supports_streaming": "true", "disable_notification": str(still).lower()}, video_file(p["video_key"]), field="video")
        elif p.get("video"):   # свой ролик файлом: играет прямо в канале
            size = {k: str(v) for k, v in zip(("width", "height", "duration"), p.get("size", []))}
            msg = call("sendVideo", {"chat_id": CHAT, "caption": cap, "parse_mode": "HTML", "supports_streaming": "true", "disable_notification": str(still).lower(), **size}, (ROOT / p["video"]).read_bytes(), field="video")
        elif p.get("photos"):
            msgs = album({"chat_id": CHAT, "caption": cap, "disable_notification": str(still).lower()}, [(ROOT / x).read_bytes() for x in p["photos"]])
            msg = msgs[0]; mark["ids"] = [m["message_id"] for m in msgs]   # снять альбом = удалить все номера
        else:
            photo = ensure_photo(p)
            msg = call("sendPhoto", {"chat_id": CHAT, "caption": cap, "parse_mode": "HTML", "disable_notification": str(still).lower()}, (ROOT / photo).read_bytes())
        if p.get("pin"):
            call("pinChatMessage", {"chat_id": CHAT, "message_id": msg["message_id"], "disable_notification": True})
        sent[p["id"]] = {"message_id": msg["message_id"], "date": msg["date"], **mark}
        SENT.write_text(json.dumps(sent, ensure_ascii=False, indent=1))
        print("отправлено", p["id"], "→ t.me/formada_uzb/" + str(msg["message_id"]))
        if p.get("poll"):   # пост уже вышел и записан: сбой опроса его не отменяет
            try:
                sent[p["id"]]["poll_id"] = send_poll(p, True, msg["message_id"])["message_id"]
                SENT.write_text(json.dumps(sent, ensure_ascii=False, indent=1)); print("опрос под постом →", sent[p["id"]]["poll_id"])
            except (Exception, SystemExit) as e: print("ОПРОС НЕ УШЁЛ:", p["id"], str(e)[:200])

if __name__ == "__main__":
    main()
