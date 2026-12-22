# SQL_project
## Описание:
SQL_project - моя курсовая работа по работе с PostgreSQL
## Установка:
1. Клонируйте репозиторий

   ```bash
   git clone https://github.com/LexaNovikov/SQL_project.git
   cd SQL_project
   ```

2. Установите Python 3.14, PostgreSQL и запустите службу PostgreSQL. Установите Poetry:

   ```bash
   pip install poetry
   ```

3. Установите зависимости проекта:

   ```bash
   poetry env use python3.14
   poetry install --no-root
   ```

4. Войдите в консоль PostgreSQL под администратором `postgres`:

   ```bash
   sudo -u postgres psql
   ```

5. Создайте пользователя и базу данных. Пользователь `plane_tracker` будет владельцем базы `kyrsach`:

   ```sql
   CREATE USER plane_tracker;
   \password plane_tracker
   CREATE DATABASE kyrsach OWNER plane_tracker;
   \q
   ```

   После команды `\password` придумайте пароль пользователя и введите его дважды.

6. Проверьте подключение к созданной базе данных от имени нового пользователя:

   ```bash
   psql -h localhost -p 5432 -U plane_tracker -d kyrsach -W
   ```

   Введите пароль, заданный на предыдущем шаге. Для выхода из консоли используйте команду `\q`.

7. Настройте доступ к API OpenSky Network:

   - Зарегистрируйтесь или войдите в свой аккаунт на [OpenSky Network](https://opensky-network.org/).
   - Откройте [страницу аккаунта](https://opensky-network.org/my-opensky/account), создайте API Client и скачайте файл `credentials.json`.
   - Поместите скачанный файл в корневую папку проекта рядом с `README.md` и `pyproject.toml`. Если файл уже существует, замените его своими учётными данными.

   Файл должен иметь следующий формат:

   ```json
   {
       "clientId": "YOUR_CLIENT_ID",
       "clientSecret": "YOUR_CLIENT_SECRET"
   }
   ```

8. Создайте файл `.env` в корневой папке проекта на основе `.env.example`:

   ```bash
   cp .env.example .env
   ```

   Откройте `.env` и заполните его параметрами подключения к PostgreSQL:

   ```dotenv
   DB_HOST=localhost
   DB_PORT=5432
   DB_USER=plane_tracker
   DB_NAME=kyrsach
   DB_PASSWORD=YOUR_DB_PASSWORD
   ```

   Замените `YOUR_DB_PASSWORD` на пароль, заданный при создании пользователя PostgreSQL. Если вы выбрали другое имя пользователя или базы данных, укажите их в `DB_USER` и `DB_NAME`.

Таблицы `countries` и `planes` создаются автоматически при инициализации `DBManager`. Пользователь PostgreSQL, созданный в шаге 5, будет владельцем этих таблиц.

## Использование:
Запустите программу из корневой папки проекта:

```bash
PYTHONPATH=. poetry run python src/main.py
```

При запуске программа пересоздаёт таблицы `countries` и `planes`, заполняет список стран и получает актуальные данные о самолётах из OpenSky Network.

**Важно.** При создании экземпляра `DBManager` существующие таблицы `countries` и `planes` удаляются вместе с данными.

По умолчанию отслеживаются Германия, Швейцария, Россия, Япония и Китай. Чтобы изменить список стран, отредактируйте кортеж с названиями стран в методе `fill_bd()` класса `DBManager`.

После загрузки данных введите ключевое слово для поиска самолётов по позывному. Программа выведет:

- количество самолётов по странам;
- список всех полученных самолётов;
- среднюю скорость самолётов;
- самолёты со скоростью выше средней;
- самолёты, позывные которых содержат введённое ключевое слово.

Скорость отображается в метрах в секунду.

### Структура базы данных

| Таблица | Столбец | Тип | Назначение |
| --- | --- | --- | --- |
| `countries` | `name` | `VARCHAR` | Название страны, первичный ключ |
| `planes` | `id` | `SERIAL` | Идентификатор записи, первичный ключ |
| `planes` | `callsign` | `VARCHAR` | Позывной самолёта |
| `planes` | `velocity` | `FLOAT` | Скорость в метрах в секунду |
| `planes` | `country` | `VARCHAR` | Внешний ключ на `countries.name` |

Метод `fill_bd()` очищает обе таблицы одной командой `TRUNCATE TABLE planes, countries`, после чего записывает страны и данные о самолётах.

## Документация:
### В пакете ```src``` лежат модули кода:

```connect_class.py```
Содержит класс AeroplanesAPI, его методы и данные

```DBManager_class.py```
Содержит класс DBManager, его методы и данные

```main.py```
Содержит точку входа программы и функции вывода результатов запросов

