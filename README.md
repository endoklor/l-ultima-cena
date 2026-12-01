<div align="center">

# 🍷 L'ultima cena: ASCII Art

**"The Last Supper" as full-screen colored ASCII art in a retro `cmd`-style window.**
**«Тайная вечеря» в виде цветного ASCII-арта на весь экран в окне в стиле `cmd`.**

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Windows-0078D6?logo=windows&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow)

**[🇬🇧 English](#-english)** · **[🇷🇺 Русский](#-русский)**

<!-- Add a screenshot: put it in the repo as preview.png and uncomment the line below -->
<!-- <img src="preview.png" alt="L'ultima cena ASCII art" width="800"> -->

</div>

---

# 🇬🇧 English

## 🎨 About

This repository is a single artwork: **the Last Supper rebuilt out of text characters**. Every symbol is colored with the color of the original pixel, so the red and blue robes, the table and the faces of the figures stay recognizable, even though the picture is made only of letters, digits and punctuation.

Run one command, and a window styled like the Windows command prompt opens with the art fitted to your screen.

## 🚀 Quick start

```bash
git clone https://github.com/endoklor/l-ultima-cena.git
cd l-ultima-cena
pip install pillow
python endoklor.py
```

That's it. The art opens in a full-screen window. The first launch downloads the image and renders it (a couple of seconds), and every next launch is almost instant thanks to the cache.

> You need an internet connection on the very first run, because the source image is loaded from the link inside the script. `tkinter` comes with the official Python installer for Windows; on Linux you may need `sudo apt install python3-tk`.

## 🕹️ Controls

| Action | How |
|---|---|
| Quit | `Esc` or `Q` |
| Resize | Just drag the window edge: the art stays centered and rescales smoothly |
| More detail | `python endoklor.py -s 5` (smaller font = more characters) |
| Bigger characters | `python endoklor.py -s 8` |
| Re-render from scratch | `python endoklor.py --no-cache` |

## ⚙️ How it's made

1. The image is reduced to a grid of characters that matches your screen and the font's proportions.
2. The brightness of each cell (with gamma correction, because the original is very dark) picks a character from a 70-symbol ramp, from a blank space to `$`.
3. The character is painted in the original pixel's color, with a boost of saturation and brightness.
4. The whole grid is rendered **once into a bitmap** and shown in the window.

**Why the window doesn't lag:** instead of thousands of colored characters in a text widget, the window shows a ready image, so resizing is smooth. Glyphs are rasterized once and reused, and the result is cached on disk.

## 🖼️ Bonus: your own image

The script isn't tied to this picture. You can feed it any image or link:

```bash
python endoklor.py photo.png
python endoklor.py https://example.com/photo.png
```

Or change the `IMAGE_URL` constant at the top of `endoklor.py` to make another image the default. Links from GitHub Raw, Dropbox and Google Drive are supported.

## 🛠️ Troubleshooting

| Problem | Solution |
|---|---|
| `ModuleNotFoundError: PIL` | `pip install pillow` |
| `No module named tkinter` | Reinstall Python with the *tcl/tk* component (Linux: `sudo apt install python3-tk`) |
| "Could not get the image" error | Check your internet connection, or that the link in `IMAGE_URL` still opens as a picture |
| Art is too coarse / too tiny | Change `-s`: smaller number = more detail |
| Too dark / too bright | Tweak `GAMMA` (lower = brighter) and `BOOST` at the top of `endoklor.py` |

Cache files live in your system temp folder (`ascii_cmd_*.png`, `ascii_dl_*`) and can be safely deleted.

## 📄 License

The code is released under the MIT License.

---

# 🇷🇺 Русский

## 🎨 О проекте

Этот репозиторий это одна работа: **«Тайная вечеря», собранная из текстовых символов**. Каждый символ окрашен в цвет исходного пикселя, поэтому красные и синие одежды, стол и лица фигур остаются узнаваемыми, хотя картина состоит только из букв, цифр и знаков препинания.

Запустите одну команду, и откроется окно в стиле командной строки Windows с артом, подогнанным под ваш экран.

## 🚀 Быстрый старт

```bash
git clone https://github.com/endoklor/l-ultima-cena.git
cd l-ultima-cena
pip install pillow
python endoklor.py
```

Всё. Арт откроется в окне на весь экран. При первом запуске скрипт скачает картинку и нарисует арт (пара секунд), а дальше благодаря кэшу всё открывается почти мгновенно.

> При самом первом запуске нужен интернет: исходная картинка загружается по ссылке, которая вписана в скрипт. `tkinter` входит в официальный установщик Python для Windows; на Linux может понадобиться `sudo apt install python3-tk`.

## 🕹️ Управление

| Действие | Как |
|---|---|
| Выход | `Esc` или `Q` |
| Изменить размер | Просто потяните край окна: арт остаётся по центру и плавно масштабируется |
| Больше деталей | `python endoklor.py -s 5` (мельче шрифт = больше символов) |
| Крупные символы | `python endoklor.py -s 8` |
| Нарисовать заново | `python endoklor.py --no-cache` |

## ⚙️ Как это сделано

1. Картинка уменьшается до сетки символов, подходящей под ваш экран и пропорции шрифта.
2. Яркость каждой ячейки (с гамма-коррекцией, потому что оригинал очень тёмный) выбирает символ из палитры в 70 знаков, от пробела до `$`.
3. Символ окрашивается в цвет исходного пикселя с усилением насыщенности и яркости.
4. Вся сетка **один раз рисуется в картинку** и выводится в окне.

**Почему окно не лагает:** вместо тысяч цветных символов в текстовом виджете окно показывает готовую картинку, поэтому размер меняется плавно. Глифы растеризуются один раз и переиспользуются, а результат кэшируется на диск.

## 🖼️ Бонус: своя картинка

Скрипт не привязан к этой картине. Ему можно передать любое изображение или ссылку:

```bash
python endoklor.py photo.png
python endoklor.py https://example.com/photo.png
```

Или измените константу `IMAGE_URL` в начале `endoklor.py`, чтобы другая картинка открывалась по умолчанию. Поддерживаются ссылки GitHub Raw, Dropbox и Google Drive.

## 🛠️ Решение проблем

| Проблема | Решение |
|---|---|
| `ModuleNotFoundError: PIL` | `pip install pillow` |
| `No module named tkinter` | Переустановите Python с компонентом *tcl/tk* (Linux: `sudo apt install python3-tk`) |
| Ошибка «Не удалось получить картинку» | Проверьте интернет и что ссылка в `IMAGE_URL` всё ещё открывается как картинка |
| Арт слишком грубый / мелкий | Измените `-s`: меньше число = больше деталей |
| Слишком тёмно / светло | Поправьте `GAMMA` (меньше = светлее) и `BOOST` в начале `endoklor.py` |

Файлы кэша лежат во временной папке системы (`ascii_cmd_*.png`, `ascii_dl_*`), их можно безопасно удалять.

## 📄 Лицензия

Код распространяется по лицензии MIT.
