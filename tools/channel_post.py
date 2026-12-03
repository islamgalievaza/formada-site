"""Публикация в Telegram-канал Formada.uz (t.me/formada_uzb) через бота-админа.
Запуск: python3 -I tools/channel_post.py "<очередь.json>" [--only id1,id2] [--dry] [--edit — заменить вышедшие посты с полем "edit": message_id]
Каждый пост: {"id", "text" (HTML Telegram), "photo": путь к картинке или null, "pin": true/false}.
Отправленные id пишутся в Канал/Отправлено.json — повторно не уходят. Ключ берётся из ~/.formada_tg_key и не печатается.
"""
import json, sys, pathlib, uuid, urllib.request
CHAT = "-1006084378685"
ROOT = pathlib.Path(__file__).resolve().parents[2]          # Портал/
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
        body += f'--{b}\r\nContent-Disposition: form-data; name="{field}"; filename="p.png"\r\nContent-Type: image/png\r\n\r\n'.encode() + file + f"\r\n--{b}--\r\n".encode()
        req = urllib.request.Request(API + method, data=body, headers={"Content-Type": f"multipart/form-data; boundary={b}"})
    else:
        req = urllib.request.Request(API + method, data=json.dumps(fields).encode(), headers={"Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=60))
    if not r.get("ok"):
        raise SystemExit(f"{method}: {r.get('description')}")
    return r["result"]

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
            print("DRY", p["id"], len(p["text"])); continue
        if p.get("photo"):
            msg = call("sendPhoto", {"chat_id": CHAT, "caption": utm(p["text"], p["id"]), "parse_mode": "HTML"}, (ROOT / p["photo"]).read_bytes())
        else:
            msg = call("sendMessage", {"chat_id": CHAT, "text": utm(p["text"], p["id"]), "parse_mode": "HTML", "link_preview_options": {"is_disabled": True}})
        if p.get("pin"):
            call("pinChatMessage", {"chat_id": CHAT, "message_id": msg["message_id"], "disable_notification": True})
        sent[p["id"]] = {"message_id": msg["message_id"], "date": msg["date"]}
        SENT.write_text(json.dumps(sent, ensure_ascii=False, indent=1))
        print("отправлено", p["id"], "→ t.me/formada_uzb/" + str(msg["message_id"]))

if __name__ == "__main__":
    main()
