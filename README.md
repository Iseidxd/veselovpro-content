# veselovpro-content

Контент блога @veselovpro и публикатор каруселей в Instagram через Graph API.

## Структура

```
carousels/
  01-proverka-podryadchika/
    slides/01.jpg … 10.jpg   1080×1350, JPEG
    caption.txt               текст под постом
    post.json                 порядок слайдов
    published.json            появляется после публикации, защищает от дубля
publisher/
  publish_ig.py               публикатор, только стандартный Python
  .env.example
.github/workflows/publish-instagram.yml   публикация кнопкой на GitHub
```

Instagram не принимает файлы, он сам скачивает слайды по ссылке. Ссылки идут через raw.githubusercontent.com с привязкой к коммиту:

```
https://raw.githubusercontent.com/Iseidxd/veselovpro-content/<коммит>/carousels/01-proverka-podryadchika/slides/01.jpg
```

Привязка к коммиту нужна, чтобы правка слайда задним числом не подменила картинку в уже собранном контейнере. Запасной вариант, CDN jsDelivr, включается строкой `URL_STYLE=jsdelivr` в `.env`.

## Новая карусель

1. Папка `carousels/NN-slug/` с `slides/*.jpg`, `caption.txt` и `post.json` по образцу первой.
2. Коммит и push.
3. `python3 publisher/publish_ig.py check carousels/NN-slug` проверит, что все ссылки отдают JPEG.

## Подключение Instagram, один раз

1. developers.facebook.com → My Apps → Create App → тип Business → продукт Instagram → «API setup with Instagram login».
2. В разделе «Generate access tokens» добавить @veselovpro, войти, выдать права `instagram_business_basic` и `instagram_business_content_publish`. Получится токен на 60 дней.
3. `cp publisher/.env.example publisher/.env`, вставить токен в `IG_ACCESS_TOKEN`.
4. `python3 publisher/publish_ig.py whoami` покажет `IG_USER_ID`, вписать его в `.env`.
5. Для публикации с GitHub: Settings → Secrets and variables → Actions → секреты `IG_ACCESS_TOKEN` и `IG_USER_ID`.

Пока приложение в режиме разработки, публиковать можно только в аккаунты, добавленные в него как тестировщики. Для своего @veselovpro этого достаточно, App Review не нужен.

## Публикация

С ноутбука:

```
python3 publisher/publish_ig.py check   carousels/01-proverka-podryadchika
python3 publisher/publish_ig.py publish carousels/01-proverka-podryadchika --dry-run
python3 publisher/publish_ig.py publish carousels/01-proverka-podryadchika
```

С GitHub: Actions → Publish to Instagram → Run workflow, папка и режим `check`, `dry-run` или `publish`. После публикации workflow сам закоммитит `published.json`.

`--dry-run` создаёт контейнеры у Instagram, но не публикует. Так проверяется, что Meta приняла все 10 картинок и подпись.

## Telegram

Карусель уходит в канал @veselovpro_marketing альбомом, файлы грузятся напрямую. Бот должен быть админом канала с правом публикации.

```
python3 publisher/publish_tg.py check   carousels/01-proverka-podryadchika
python3 publisher/publish_tg.py publish carousels/01-proverka-podryadchika
```

В Instagram карусель уходит целиком, в Telegram с декабря 2026 уходит только первый слайд и текст поста из `tg_post.txt`. Текст до 1024 символов становится подписью к фото, длиннее (до 4096) уходит сообщением с первым слайдом крупным превью над текстом. Изредка Telegram превью не рисует, поэтому после публикации стоит глянуть в канал. Если `tg_post.txt` нет, берётся `caption_tg.txt`. Старый режим альбомом включается в `post.json` строкой `"tg_mode": "album"`.

С GitHub: Actions → Publish to Telegram, секрет `TG_BOT_TOKEN`.

## Автопостинг

Каждый день в 08:37 по Москве cron на сервере запускает публикацию на GitHub, и он публикует следующую карусель из очереди в Instagram и в Telegram, у каждой площадки своя очередь. В очереди стоят папки в `carousels/`, у которых в `post.json` указано `"status": "ready"` и ещё нет `published.json` (Instagram) или `published_tg.json` (Telegram). Порядок публикации задаёт номер в имени папки. Если очередь пуста, в этот день ничего не выходит.

Чтобы поставить карусель в очередь, положи папку и пропиши `"status": "ready"`. Чтобы придержать её, поставь `"draft"`.

Нужны секреты `IG_ACCESS_TOKEN` и `TG_BOT_TOKEN`. Площадка без секрета пропускается. Проверить вручную: Actions → Autopost → Run workflow.

## Токен

Живёт 60 дней. Продлевать не реже раза в 50 дней:

```
python3 publisher/publish_ig.py refresh-token
```

Новый токен вставить в `publisher/.env` и в секрет на GitHub. Лимит публикаций в сутки: `python3 publisher/publish_ig.py limit`.
