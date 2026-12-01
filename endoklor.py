#!/usr/bin/env python3
"""Цветной ASCII-арт в окне в стиле cmd, на весь экран (оптимизированная версия).

Запуск:
    python endoklor.py                 # ссылка на фото в IMAGE_URL 

Выход: Esc, Q или закрыть окно.
Зависимость: pip install pillow   (tkinter уже есть в Python для Windows)

Оптимизация:
  * арт рисуется ОДИН раз в картинку и показывается на Canvas (никаких тысяч
    цветных символов в Text, которые тормозят при изменении размера);
  * символы рисуются через кэш масок глифов (paste), а не draw.text на каждую ячейку;
  * при изменении размера окна картинка сразу остаётся по центру, а масштаб
    пересчитывается один раз, когда вы закончили тянуть окно;
  * готовая картинка кэшируется на диск - повторный запуск почти мгновенный.
"""
import argparse
import hashlib
import math
import os
import re
import sys
import tempfile
import urllib.request

from PIL import Image, ImageEnhance, ImageFont, ImageOps

IMAGE_URL = "https://cdn.phototourl.com/anon/2026-12-01-622cef80-f2b3-4d62-80b5-5ed40183b986.png"

RAMP = " .'`^\",:;Il!i><~+_-?][}{1)(|/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
GAMMA = 0.55
BOOST = 1.15
CACHE_VERSION = "2"


def load_font(px):
    for name in ("consola.ttf", "cour.ttf", "DejaVuSansMono.ttf", "LiberationMono-Regular.ttf"):
        try:
            return ImageFont.truetype(name, px)
        except OSError:
            continue
    return ImageFont.load_default()


def render_ascii(src, font_px, avail_w, avail_h):
    font = load_font(font_px)
    ascent, descent = font.getmetrics()
    cell_w = font.getlength("M")
    cell_h = ascent + descent

    width = max(1, int(avail_w // cell_w))
    height = max(1, int(width * src.height / src.width * cell_w / cell_h))
    if height * cell_h > avail_h:
        height = max(1, int(avail_h // cell_h))
        width = max(1, int(height * cell_h / cell_w * src.width / src.height))

    small = src.resize((width, height), Image.LANCZOS)
    gray = ImageOps.autocontrast(small.convert("L"))
    gray = gray.point(lambda v: int(255 * (v / 255) ** GAMMA))
    color = ImageEnhance.Color(small).enhance(1.3)
    color = color.point(lambda v: min(255, int(255 * (v / 255) ** GAMMA * BOOST)))

    n = len(RAMP) - 1
    gdata, cdata = gray.getdata(), color.getdata()

    mask_w = math.ceil(cell_w) + 1
    masks = {}
    for ch in RAMP:
        if ch == " ":
            continue
        m = Image.new("L", (mask_w, cell_h), 0)
        from PIL import ImageDraw
        ImageDraw.Draw(m).text((0, 0), ch, font=font, fill=255)
        masks[ch] = m

    out = Image.new("RGB", (round(width * cell_w) + 2, height * cell_h), (0, 0, 0))
    for y in range(height):
        row = y * width
        py = y * cell_h
        for x in range(width):
            ch = RAMP[gdata[row + x] * n // 255]
            if ch != " ":
                out.paste(cdata[row + x], (int(x * cell_w), py), masks[ch])
    return out


def normalize_url(url):
    # Google Drive: .../file/d/<ID>/view  ->  прямая загрузка
    m = re.search(r"drive\.google\.com/file/d/([\w-]+)", url)
    if m:
        return "https://drive.google.com/uc?export=download&id=" + m.group(1)
    # Dropbox: dl=0 -> dl=1
    if "dropbox.com" in url:
        return re.sub(r"dl=0", "dl=1", url) if "dl=" in url else url + ("&" if "?" in url else "?") + "dl=1"
    return url


def fetch_image(source, use_cache=True):
    if not re.match(r"https?://", source, re.I):
        return source
    url = normalize_url(source)
    local = os.path.join(tempfile.gettempdir(),
                         "ascii_dl_%s" % hashlib.md5(url.encode()).hexdigest()[:16])
    if use_cache and os.path.exists(local):
        return local
    print("Скачиваю картинку...")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r, open(local, "wb") as f:
            f.write(r.read())
        Image.open(local).verify()
    except Exception as e:
        if os.path.exists(local):
            os.remove(local)
        sys.exit("Не удалось получить картинку по ссылке: %s\n"
                 "Нужна ПРЯМАЯ ссылка на файл (она должна открываться как картинка, "
                 "а не как страница)." % e)
    return local


def cached_render(path, font_px, avail_w, avail_h, use_cache=True):
    st = os.stat(path)
    key = "|".join(map(str, (CACHE_VERSION, os.path.abspath(path), st.st_mtime_ns, st.st_size,
                             font_px, avail_w, avail_h, GAMMA, BOOST)))
    cache = os.path.join(tempfile.gettempdir(),
                         "ascii_cmd_%s.png" % hashlib.md5(key.encode()).hexdigest()[:16])
    if use_cache and os.path.exists(cache):
        try:
            return Image.open(cache).convert("RGB")
        except Exception:
            pass
    img = render_ascii(Image.open(path).convert("RGB"), font_px, avail_w, avail_h)
    try:
        img.save(cache)
    except OSError:
        pass
    return img


def main():
    p = argparse.ArgumentParser(description="Цветной ASCII-арт в окне как cmd")
    p.add_argument("image", nargs="?", default=None, help="путь к картинке или ссылка (http/https)")
    p.add_argument("-s", "--size", type=int, default=6, help="размер шрифта (меньше = детальнее)")
    p.add_argument("--no-cache", action="store_true", help="не использовать кэш")
    a = p.parse_args()

    import tkinter as tk
    from PIL import ImageTk

    root = tk.Tk()
    root.title(r"C:\Windows\system32\cmd.exe")
    root.configure(bg="black")
    try:
        root.state("zoomed")            # развернуть на весь экран (Windows)
    except tk.TclError:
        root.attributes("-fullscreen", True)
    root.update_idletasks()

    avail_w = root.winfo_screenwidth() - 10
    avail_h = root.winfo_screenheight() - 90   # запас на заголовок окна и панель задач
    font_px = max(4, round(a.size * 4 / 3))    # pt -> px

    path = fetch_image(a.image or IMAGE_URL or "IMG_1489.PNG", not a.no_cache)
    print("Рисую арт (при первом запуске пара секунд, потом из кэша)...")
    base = cached_render(path, font_px, avail_w, avail_h, not a.no_cache)
    W, H = base.size

    canvas = tk.Canvas(root, bg="black", highlightthickness=0, cursor="arrow")
    canvas.pack(fill="both", expand=True)
    item = canvas.create_image(0, 0, anchor="center")
    state = {"photo": None, "size": None, "after": None}

    def redraw():
        state["after"] = None
        cw, ch = max(1, canvas.winfo_width()), max(1, canvas.winfo_height())
        scale = min(cw / W, ch / H)
        size = (max(1, int(W * scale)), max(1, int(H * scale)))
        if size != state["size"]:               # то же разрешение - ничего не делаем
            img = base if size == (W, H) else base.resize(size, Image.LANCZOS)
            state["photo"] = ImageTk.PhotoImage(img)
            state["size"] = size
            canvas.itemconfig(item, image=state["photo"])

    def on_resize(event):
        canvas.coords(item, event.width // 2, event.height // 2)   # мгновенно: только сдвиг
        if state["after"]:
            root.after_cancel(state["after"])
        state["after"] = root.after(120, redraw)                   # масштаб - после паузы

    canvas.bind("<Configure>", on_resize)
    root.bind("<Escape>", lambda e: root.destroy())
    root.bind("q", lambda e: root.destroy())
    root.after(10, redraw)
    root.mainloop()


if __name__ == "__main__":
    main()
