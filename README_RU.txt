KIMO PRODUCTION — Telegram-бот для Railway

В архиве: bot.py, requirements.txt, Procfile, runtime.txt, .env.example.

ЗАГРУЗКА В GITHUB
1. Откройте репозиторий kimo-production-bot.
2. Нажмите Add file → Upload files.
3. Распакуйте ZIP и загрузите ВСЕ файлы из архива в корень репозитория.
4. bot.py и requirements.txt должны лежать рядом с README.md, не во вложенной папке.
5. Нажмите Commit changes.

НАСТРОЙКА RAILWAY
1. Откройте проект Railway и сервис бота.
2. Перейдите в Variables и добавьте:
   BOT_TOKEN — секретный токен из BotFather.
   ADMIN_ID — ваш числовой Telegram ID.
   CHANNEL_URL — https://t.me/kimoproduct
3. Сохраните переменные и дождитесь нового Deploy.
4. В Deployments проверьте успешный статус.

Команда запуска: python bot.py

Бот показывает услуги и ориентировочные цены, ведёт в канал-портфолио,
собирает заявки и отправляет их администратору.

Никому не отправляйте токен бота. Если токен оказался в открытом доступе,
отзовите его через BotFather и создайте новый.

Работа бота зависит от доступности и условий тарифа Railway; пробный период
может иметь ограничения или требовать оплаты.
