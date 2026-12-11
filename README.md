# ArticlesService — отдельная лабораторная работа
Самостоятельный Django-проект, не связанный с TravelGuide. Модель Article: id, title, content, created_at, updated_at (пять полей, как в сохранённом модуле). Список, создание и редактирование статей, REST API, административная панель. База SQLite создаётся при миграции. Сохранённые данные статей не обнаружены — при первом запуске список пуст.

## Запуск на Windows (PowerShell)
Установите Python 3.12 и Git. Распакуйте ZIP и откройте папку, где находится `manage.py`, в Visual Studio или VS Code. В терминале выполните:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
```
```powershell
.\.venv\Scripts\python.exe manage.py runserver 8001
```
Откройте http://127.0.0.1:8001/.

| URL | Назначение |
| --- | --- |
| `/articles/` | Список статей |
| `/articles/create/` | Создание |
| `/articles/1/edit/` | Редактирование (если запись с id=1 существует) |
| `/api/articles/` | GET, POST |
| `/api/articles/1/` | GET, PUT, PATCH |
| `/admin/` | Администрирование |

Пример JSON для POST: `{"title":"Первая статья","content":"Текст статьи"}`. Для админки создайте пользователя через `createsuperuser`. Для тестов: `.\.venv\Scripts\python.exe manage.py test articles`. API учебный, доступен без авторизации локально; не выставляйте его в интернет без настройки прав.

## Загрузка в отдельный репозиторий GitHub
Создайте на GitHub пустой репозиторий (без автоматически созданного README). В терминале папки проекта выполните:

```powershell
git init
git add .
git status
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/REPOSITORY_NAME.git
git push -u origin main
```
Замените `YOUR_USERNAME/REPOSITORY_NAME` на свои данные. Если Git впервые просит имя и email, укажите свои через `git config --global user.name` и `git config --global user.email`. Не добавляйте `.venv`, `.env` или локальную базу принудительно. GitHub хранит код; Django запускается локально или на специально настроенном хостинге. Конфигурация предназначена для локальной учебной демонстрации, не для публичного развёртывания. Для публичного сервера требуются актуальные поддерживаемые зависимости, секретный ключ из окружения и DEBUG=0.
