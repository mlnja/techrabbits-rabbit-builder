# Собери своего кролика 🐰

Конструктор маскота TechRabbits: выбираешь фон, очки, шапку, что в лапах, одежду и обувь, потом скачиваешь PNG 1080×1080 или делишься ссылкой.

Это статический сайт без бэкенда: `index.html` загружает `data.json` и собирает SVG прямо в браузере. Работает и на телефоне, и на десктопе.

## Структура

```
public/          ← это и есть сайт, его деплоим
  index.html     SPA (HTML + JS, без зависимостей)
  data.json      все слои и превьюшки (генерируется)
source/
  rabbit-base.svg  базовый кролик со слотами <!--BG-->, <!--GLASSES-->, <!--HEAD-->, <!--ITEM--> и т.д.
scripts/         Python-скрипты, которые рисуют варианты и собирают data.json
```

## Как пересобрать data.json

Нужен Python 3.10+.

```bash
pip install -r requirements.txt
python3 scripts/build_app_data.py
```

Скрипт перезапишет `public/data.json`. Новые варианты добавляются в модули в `scripts/` (например `more_items.py`, `more_hats.py`, `bg3_*.py`) и в список слотов в `scripts/build_app_data.py`.

Проверить локально:

```bash
cd public && python3 -m http.server 8000
# открыть http://localhost:8000
```

## Бесплатный деплой

Сборка на хостинге не нужна, `data.json` уже лежит в репе. Нужно только указать папку `public`.

**Cloudflare Pages**: Workers & Pages → Create → Pages → Connect to Git → выбрать репу. Framework preset: None, Build command: пусто, Build output directory: `public`.

**Netlify**: Add new site → Import from Git → выбрать репу. Build command: пусто, Publish directory: `public`.

**GitHub Pages**: в репе уже есть `.github/workflows/pages.yml`. В Settings → Pages → Source выбрать **GitHub Actions**, дальше каждый пуш в `main` публикует `public/`.
