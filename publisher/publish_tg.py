#!/usr/bin/env python3
"""Публикация карусели в Telegram-канал.

Режим по умолчанию (single): первый слайд + текст поста из tg_post.txt
(или caption_tg.txt). Текст до 1024 символов уходит подписью к фото (sendPhoto),
длиннее (до 4096) уходит сообщением с первым слайдом крупным превью над текстом
(после публикации глянуть в канал: изредка Telegram превью не рисует).
Режим album (альбом из всех слайдов) включается в post.json: "tg_mode": "album".

  python3 publisher/publish_tg.py check   carousels/01-proverka-podryadchika
  python3 publisher/publish_tg.py publish carousels/01-proverka-podryadchika [--force]

Настройки: TG_BOT_TOKEN и TG_CHAT_ID (например @veselovpro_marketing) в publisher/.env
или в окружении. Файлы уходят в Telegram напрямую, хостинг не нужен.
"""
import argparse
import subprocess
import json
import mimetypes
import os
import sys
import uuid
import urllib.error
import urllib.request
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from publish_ig import ROOT, env, load_env, load_post  # noqa: E402

CAPTION_LIMIT = 1024  # подпись к фото/альбому в Telegram
MESSAGE_LIMIT = 4096
REPO = "Iseidxd/veselovpro-content"
PHOTO_LIMIT = 10 * 1024 * 1024


def api(method, fields=None, files=None):
    token = env("TG_BOT_TOKEN", required=True)
    url = f"https://api.telegram.org/bot{token}/{method}"
    if not files:
        import urllib.parse
        req = urllib.request.Request(url, data=urllib.parse.urlencode(fields or {}).encode(), method="POST",
                                     headers={"Content-Type": "application/x-www-form-urlencoded"})
        return _call(req, method)
    boundary = uuid.uuid4().hex
    body = bytearray()
    for k, v in (fields or {}).items():
        body += f"--{boundary}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n".encode()
        body += str(v).encode() + b"\r\n"
    for name, path in (files or {}).items():
        ctype = mimetypes.guess_type(path)[0] or "application/octet-stream"
        body += (f"--{boundary}\r\nContent-Disposition: form-data; name=\"{name}\"; "
                 f"filename=\"{os.path.basename(path)}\"\r\nContent-Type: {ctype}\r\n\r\n").encode()
        with open(path, "rb") as f:
            body += f.read()
        body += b"\r\n"
    body += f"--{boundary}--\r\n".encode()
    req = urllib.request.Request(url, data=bytes(body), method="POST",
                                 headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    return _call(req, method)


def _call(req, method):
    raw = b""
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            raw = r.read()
    except urllib.error.HTTPError as e:
        raw = e.read() or b""
        if not raw:
            sys.exit(f"Telegram {method}: HTTP {e.code} {e.reason}")
    try:
        data = json.loads(raw)
    except ValueError:
        sys.exit(f"Telegram {method}: не JSON: {raw[:200]!r}")
    if not data.get("ok"):
        sys.exit(f"Telegram {method}: {data.get('error_code')} {data.get('description')}")
    return data["result"]


def tg_mode(post):
    return post.get("tg_mode", "single")


def validate(abs_folder, post, caption):
    errors = []
    if tg_mode(post) == "single":
        if not post["slides"]:
            errors.append("Нет слайдов")
        if len(caption) > MESSAGE_LIMIT:
            errors.append(f"Текст {len(caption)} символов, лимит сообщения Telegram {MESSAGE_LIMIT}")
        p = os.path.join(abs_folder, post["slides"][0]) if post["slides"] else ""
        if p and not os.path.exists(p):
            errors.append(f"{post['slides'][0]}: файла нет")
        return errors
    if not 2 <= len(post["slides"]) <= 10:
        errors.append(f"{len(post['slides'])} слайдов, альбом Telegram принимает от 2 до 10")
    if len(caption) > CAPTION_LIMIT:
        errors.append(f"Подпись {len(caption)} символов, у альбома лимит {CAPTION_LIMIT}. "
                      f"Сократи или положи текст для Telegram в caption_tg.txt")
    for s in post["slides"]:
        p = os.path.join(abs_folder, s)
        if not os.path.exists(p):
            errors.append(f"{s}: файла нет")
        elif os.path.getsize(p) > PHOTO_LIMIT:
            errors.append(f"{s}: больше 10 МБ")
    return errors


def tg_caption(abs_folder, caption):
    for name in ("tg_post.txt", "caption_tg.txt"):
        alt = os.path.join(abs_folder, name)
        if os.path.exists(alt):
            with open(alt, encoding="utf-8") as f:
                return f.read().strip()
    return caption


def raw_url(rel_folder, slide):
    ref = os.environ.get("CONTENT_REF") or subprocess.run(
        ["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip() or "main"
    return f"https://raw.githubusercontent.com/{REPO}/{ref}/{rel_folder}/{slide}"


def send_single(chat_id, abs_folder, rel, post, text):
    slide = post["slides"][0]
    if len(text) <= CAPTION_LIMIT:
        msg = api("sendPhoto", {"chat_id": chat_id, "caption": text},
                  {"photo": os.path.join(abs_folder, slide)})
        return [msg]
    # Длинный текст: сообщение с первым слайдом крупным превью над текстом.
    # Перед отправкой ждём, пока картинка отдаётся по ссылке: для свежего коммита
    # raw.githubusercontent может первые секунды отвечать 404, и тогда Telegram рисует пост без превью.
    url = raw_url(rel, slide)
    wait_url(url)
    preview = {"url": url, "prefer_large_media": True, "show_above_text": True}
    msg = api("sendMessage", {"chat_id": chat_id, "text": text,
                              "link_preview_options": json.dumps(preview)})
    return [msg]


def wait_url(url, tries=12, pause=5):
    import time
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, method="GET"), timeout=20) as r:
                if r.status == 200 and (r.headers.get("Content-Type") or "").startswith("image/"):
                    if i:
                        time.sleep(10)  # дать CDN разойтись
                    return
        except urllib.error.URLError:
            pass
        time.sleep(pause)
    sys.exit(f"Картинка для превью не открывается: {url}")


def cmd_check(args):
    abs_folder, rel, post, caption = load_post(args.folder)
    caption = tg_caption(abs_folder, caption)
    errors = validate(abs_folder, post, caption)
    me = api("getMe")
    chat_id = env("TG_CHAT_ID", required=True)
    chat = api("getChat", {"chat_id": chat_id})
    member = api("getChatMember", {"chat_id": chat_id, "user_id": me["id"]})
    can_post = member.get("status") == "creator" or member.get("can_post_messages")
    print(f"Бот @{me['username']}, канал «{chat.get('title')}», статус бота: {member.get('status')}")
    if not can_post:
        errors.append("Бот не может публиковать в канал: сделай его админом с правом «Публикация сообщений»")
    print(f"Режим: {tg_mode(post)}, слайдов: {len(post['slides'])}, текст: {len(caption)} символов")
    if errors:
        sys.exit("Ошибки:\n - " + "\n - ".join(errors))
    print("Всё готово к публикации.")


def send_album(chat_id, abs_folder, post, caption):
    media, files = [], {}
    for i, s in enumerate(post["slides"]):
        key = f"p{i:02d}"
        files[key] = os.path.join(abs_folder, s)
        item = {"type": "photo", "media": f"attach://{key}"}
        if i == 0 and caption:
            item["caption"] = caption
        media.append(item)
    return api("sendMediaGroup", {"chat_id": chat_id, "media": json.dumps(media, ensure_ascii=False)}, files)


def cmd_publish(args):
    abs_folder, rel, post, caption = load_post(args.folder)
    caption = tg_caption(abs_folder, caption)
    log_path = os.path.join(abs_folder, "published_tg.json")
    if os.path.exists(log_path) and not args.force:
        with open(log_path, encoding="utf-8") as f:
            prev = json.load(f)
        sys.exit(f"Уже опубликовано {prev.get('published_at')}: {prev.get('link')}\nПовторно только с --force")
    errors = validate(abs_folder, post, caption)
    if errors:
        sys.exit("Ошибки:\n - " + "\n - ".join(errors))

    chat_id = env("TG_CHAT_ID", required=True)
    if tg_mode(post) == "single":
        msgs = send_single(chat_id, abs_folder, rel, post, caption)
    else:
        msgs = send_album(chat_id, abs_folder, post, caption)
    first = msgs[0]
    username = first.get("chat", {}).get("username")
    link = f"https://t.me/{username}/{first['message_id']}" if username else None
    record = {
        "chat_id": chat_id,
        "message_ids": [m["message_id"] for m in msgs],
        "link": link,
        "published_at": datetime.now(timezone.utc).isoformat(),
    }
    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(record, f, ensure_ascii=False, indent=2)
    print(f"Опубликовано: {link or record['message_ids']}")


def find_next():
    """Первая по порядку карусель со статусом ready, ещё не опубликованная в Telegram."""
    base = os.path.join(ROOT, "carousels")
    for name in sorted(os.listdir(base)):
        folder = os.path.join(base, name)
        pj = os.path.join(folder, "post.json")
        if not os.path.isfile(pj) or os.path.exists(os.path.join(folder, "published_tg.json")):
            continue
        with open(pj, encoding="utf-8") as f:
            if json.load(f).get("status") == "ready":
                return f"carousels/{name}"
    return None


def cmd_next(args):
    folder = find_next()
    if not folder:
        print("Очередь пуста: нет каруселей со статусом ready")
        if os.environ.get("GITHUB_OUTPUT"):
            with open(os.environ["GITHUB_OUTPUT"], "a") as f:
                f.write("folder=\n")
        return
    print(f"Следующая: {folder}")
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as f:
            f.write(f"folder={folder}\n")
    if not args.dry_run:
        args.folder, args.force = folder, False
        cmd_publish(args)


def main():
    load_env()
    p = argparse.ArgumentParser(description="Публикация карусели в Telegram-канал")
    sub = p.add_subparsers(dest="cmd", required=True)
    sp = sub.add_parser("check")
    sp.add_argument("folder")
    sp = sub.add_parser("publish")
    sp.add_argument("folder")
    sp.add_argument("--force", action="store_true")
    sp = sub.add_parser("next", help="опубликовать следующую карусель из очереди")
    sp.add_argument("--dry-run", action="store_true")
    args = p.parse_args()
    {"check": cmd_check, "publish": cmd_publish, "next": cmd_next}[args.cmd](args)


if __name__ == "__main__":
    main()
