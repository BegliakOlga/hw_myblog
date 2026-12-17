# Мой блог на Django (Домашнее задание)

Учебный веб-проект блога, разработанный на фреймворке Django с использованием базы данных PostgreSQL.

## Реализованный функционал
* Просмотр списка всех опубликованных постов.
* Просмотр детальной страницы отдельного поста.
* Автоматический редирект с главной страницы на список постов.
* Наследование и расширение HTML-шаблонов (`base.html`, `post_list.html`, `post_detail.html`).
* Управление постами через стандартную админ-панель Django.

## Технологии
* Python 3
* Django
* PostgreSQL
* python-dotenv

## Как запустить проект локально

1. Клонируйте репозиторий:
   ```bash
   git clone <https://github.com/BegliakOlga/hw_myblog>
   cd hw_myblog
   ```

2. Создайте и активируйте виртуальное окружение:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

4. Создайте файл `.env` в корне проекта и укажите данные для подключения к PostgreSQL:
   ```env
   DB_NAME=имя_базы
   DB_USER=пользователь
   DB_PASSWORD=пароль
   DB_HOST=localhost
   DB_PORT=5432
   ```

5. Примените миграции и запустите сервер:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```