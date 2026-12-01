<div align="center">

# 🖼️ ASCII Cmd Window

**Turn any image into full-screen, colored ASCII art in a retro `cmd`-style window.**
**Превращает любую картинку в цветной ASCII-арт на весь экран в окне в стиле `cmd`.**

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Pillow](https://img.shields.io/badge/Pillow-8.0%2B-green)
![Platform](https://img.shields.io/badge/Windows-0078D6?logo=windows&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow)

**[🇬🇧 English](#-english)** · **[🇷🇺 Русский](#-русский)**

<!-- Add a screenshot: put it in the repo as preview.png and uncomment the line below -->
<!-- <img src="preview.png" alt="Preview" width="800"> -->

</div>

---

# 🇬🇧 English

## ✨ Features

- 🎨 **True-color ASCII art**: every character takes its color from the original pixel (with gamma/saturation boost, so even dark paintings stay readable)
- 🖥️ **Looks like `cmd`**: black background, Consolas font, `C:\Windows\system32\cmd.exe` title
- 📐 **Auto-fit to your screen**: the art is sized to your display and keeps the image's aspect ratio
- ⚡ **Fast and smooth**: no lag when resizing the window (see [how it works](#-how-it-works))
- 🌐 **Load by URL**: pass a link, or hardcode one in the script; GitHub Raw, Dropbox and Google Drive share links work
- 💾 **Smart caching**: the rendered art and downloaded images are cached, so the second launch is almost instant
- 📦 **One file, one dependency**: just `endoklor.py` and Pillow

## 🚀 Quick start

```bash
git clone https://github.com/endoklor/l-ultima-cena.git
cd l-ultima-cena
pip install pillow
python endoklor.py photo.png
```

> `tkinter` ships with the official Python installer for Windows. On Linux you may need: `sudo apt install python3-tk`.

## 🕹️ Usage

```bash
python endoklor.py                     # uses IMAGE_URL from the code, or IMG_1489.PNG
python endoklor.py photo.png           # local file
python endoklor.py https://example.com/photo.png   # by link
python endoklor.py photo.png -s 5      # smaller font = more detail
python endoklor.py photo.png --no-cache  # ignore cache and re-render
```

**Hotkeys:** `Esc` or `Q`: quit.

### Options

| Option | Description | Default |
|---|---|---|
| `image` | Path to an image **or** an `http(s)` link | `IMAGE_URL` → `IMG_1489.PNG` |
| `-s`, `--size` | Font size. Smaller = more characters = more detail | `6` |
| `--no-cache` | Don't use cached render / downloaded image | off |

### Hardcode a link in the script

Open `endoklor.py` and fill in the constant at the top:

```python
IMAGE_URL = "https://raw.githubusercontent.com/endoklor/l-ultima-cena/main/photo.png"
```

Now `python endoklor.py` with no arguments is enough. A command-line argument always overrides it.

### Supported links

| Host | What to use |
|---|---|
| **GitHub** | Open the file → **Raw** → copy the URL (`raw.githubusercontent.com/...`) |
| **Dropbox** | Regular share link, `dl=0` is converted to `dl=1` automatically |
| **Google Drive** | `.../file/d/<ID>/view` link (file must be shared "anyone with the link") |
| **Imgur & others** | A **direct** link to the file (ends with `.png` / `.jpg`) |

If the link points to a web page instead of an image, the script tells you so.

## ⚙️ How it works

1. The image is resized to a character grid that matches your screen and the font's cell proportions.
2. Brightness (with gamma correction) picks a character from a 70-symbol ramp, from ` ` to `$`.
3. The character's color is taken from the original pixel, with a boost of saturation and brightness.
4. The whole grid is **rendered once into a bitmap** and shown on a `Canvas`.

### Why it's fast

| Optimization | Effect |
|---|---|
| Render to an image instead of thousands of colored characters in a `Text` widget | Resizing the window no longer re-lays out tens of thousands of glyphs |
| Glyph mask cache + `paste` instead of `draw.text` per cell | Each character is rasterized only once; much faster rendering |
| Debounced resize: the image stays centered instantly, rescaling happens once after you stop dragging | Smooth window resizing |
| Disk cache (rendered art + downloaded images, in the system temp folder) | Repeated launches open almost instantly |

## 🛠️ Troubleshooting

| Problem | Solution |
|---|---|
| `FileNotFoundError` | Check the file name/path, or run `dir *.png`. Use quotes if the name has spaces |
| `ModuleNotFoundError: PIL` | `pip install pillow` |
| `No module named tkinter` | Reinstall Python with the *tcl/tk* component (Linux: `sudo apt install python3-tk`) |
| "Not an image" error for a link | You need a **direct** link to the file, not a page with the picture |
| Art is too coarse / too tiny | Change `-s`: `-s 5` for more detail, `-s 8` for bigger characters |
| Image is too dark / too bright | Tweak `GAMMA` (lower = brighter) and `BOOST` at the top of the script |

## 📁 Cache

Cached files are stored in your system temp folder as `ascii_cmd_*.png` (rendered art) and `ascii_dl_*` (downloaded images). They are safe to delete at any time.

## 📄 License

MIT. Do whatever you like, a star ⭐ is always appreciated.

---

# 🇷🇺 Русский

## ✨ Возможности

- 🎨 **Цветной ASCII-арт**: каждый символ берёт цвет из исходного пикселя (с усилением гаммы и насыщенности, поэтому даже тёмные картины читаются)
- 🖥️ **Выглядит как `cmd`**: чёрный фон, шрифт Consolas, заголовок `C:\Windows\system32\cmd.exe`
- 📐 **Автоподгонка под экран**: арт подстраивается под размер дисплея с сохранением пропорций картинки
- ⚡ **Быстро и плавно**: никаких лагов при изменении размера окна (см. [как это работает](#️-как-это-работает))
- 🌐 **Загрузка по ссылке**: передайте ссылку или впишите её прямо в скрипт; работают GitHub Raw, Dropbox и Google Drive
- 💾 **Умный кэш**: готовый арт и скачанные картинки кэшируются, повторный запуск почти мгновенный
- 📦 **Один файл, одна зависимость**: только `endoklor.py` и Pillow

## 🚀 Быстрый старт

```bash
git clone https://github.com/endoklor/l-ultima-cena.git
cd l-ultima-cena
pip install pillow
python endoklor.py photo.png
```

> `tkinter` входит в официальный установщик Python для Windows. На Linux может понадобиться: `sudo apt install python3-tk`.

## 🕹️ Использование

```bash
python endoklor.py                     # ссылка из IMAGE_URL в коде, либо IMG_1489.PNG
python endoklor.py photo.png           # локальный файл
python endoklor.py https://example.com/photo.png   # по ссылке
python endoklor.py photo.png -s 5      # мельче шрифт = больше деталей
python endoklor.py photo.png --no-cache  # игнорировать кэш и нарисовать заново
```

**Горячие клавиши:** `Esc` или `Q`: выход.

### Параметры

| Параметр | Описание | По умолчанию |
|---|---|---|
| `image` | Путь к картинке **или** ссылка `http(s)` | `IMAGE_URL` → `IMG_1489.PNG` |
| `-s`, `--size` | Размер шрифта. Меньше = больше символов = больше деталей | `6` |
| `--no-cache` | Не использовать кэш арта и скачанных картинок | выкл. |

### Ссылка прямо в коде

Откройте `endoklor.py` и заполните константу в начале файла:

```python
IMAGE_URL = "https://raw.githubusercontent.com/endoklor/l-ultima-cena/main/photo.png"
```

Теперь достаточно запустить `python endoklor.py` без аргументов. Аргумент командной строки всегда главнее ссылки в коде.

### Какие ссылки поддерживаются

| Хостинг | Что использовать |
|---|---|
| **GitHub** | Откройте файл → **Raw** → скопируйте URL (`raw.githubusercontent.com/...`) |
| **Dropbox** | Обычная ссылка «Поделиться», `dl=0` автоматически заменяется на `dl=1` |
| **Google Drive** | Ссылка `.../file/d/<ID>/view` (файл должен быть открыт «всем, у кого есть ссылка») |
| **Imgur и другие** | **Прямая** ссылка на файл (заканчивается на `.png` / `.jpg`) |

Если ссылка ведёт на веб-страницу, а не на картинку, скрипт сообщит об этом.

## ⚙️ Как это работает

1. Картинка уменьшается до сетки символов, подходящей под ваш экран и пропорции ячейки шрифта.
2. Яркость (с гамма-коррекцией) выбирает символ из палитры в 70 знаков, от ` ` до `$`.
3. Цвет символа берётся из исходного пикселя с усилением насыщенности и яркости.
4. Вся сетка **один раз рисуется в картинку** и выводится на `Canvas`.

### Почему это быстро

| Оптимизация | Эффект |
|---|---|
| Рендер в картинку вместо тысяч цветных символов в виджете `Text` | При изменении размера окна больше не пересчитываются десятки тысяч глифов |
| Кэш масок глифов + `paste` вместо `draw.text` на каждую ячейку | Каждый символ растеризуется один раз, рендер заметно быстрее |
| Отложенный ресайз: картинка мгновенно остаётся по центру, масштаб пересчитывается один раз, когда вы перестали тянуть окно | Плавное изменение размера окна |
| Кэш на диске (готовый арт и скачанные картинки, во временной папке системы) | Повторный запуск открывается почти мгновенно |

## 🛠️ Решение проблем

| Проблема | Решение |
|---|---|
| `FileNotFoundError` | Проверьте имя файла и путь, выполните `dir *.png`. Если в имени есть пробелы, возьмите его в кавычки |
| `ModuleNotFoundError: PIL` | `pip install pillow` |
| `No module named tkinter` | Переустановите Python с компонентом *tcl/tk* (Linux: `sudo apt install python3-tk`) |
| Ошибка «не картинка» для ссылки | Нужна **прямая** ссылка на файл, а не на страницу с картинкой |
| Арт слишком грубый / слишком мелкий | Измените `-s`: `-s 5` для большей детализации, `-s 8` для крупных символов |
| Картинка слишком тёмная / светлая | Поправьте `GAMMA` (меньше = светлее) и `BOOST` в начале скрипта |

## 📁 Кэш

Кэш лежит во временной папке системы: `ascii_cmd_*.png` (готовый арт) и `ascii_dl_*` (скачанные картинки). Их можно безопасно удалять в любой момент.

## 📄 Лицензия

MIT. Делайте что хотите, а звезда ⭐ всегда приятна.
