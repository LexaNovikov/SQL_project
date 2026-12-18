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

6. Подключитесь к созданной базе данных от имени нового пользователя:

   ```bash
   psql -h localhost -p 5432 -U plane_tracker -d kyrsach -W
   ```

   Введите пароль, заданный на предыдущем шаге.

7. Создайте таблицы `countries` (страны, воздушное пространство которых отслеживается) и `planes` (самолёты):

   ```sql
   CREATE TABLE countries (
       id SERIAL PRIMARY KEY,
       name TEXT NOT NULL UNIQUE
   );

   CREATE TABLE planes (
       id SERIAL PRIMARY KEY,
       callsign TEXT,
       velocity DOUBLE PRECISION,
       country TEXT NOT NULL REFERENCES countries(name)
   );
   ```

   Столбец `velocity` хранит скорость самолёта в метрах в секунду. Поля `callsign` и `velocity` могут быть пустыми, если OpenSky не предоставил соответствующие данные. Поскольку таблицы созданы от имени `plane_tracker`, у пользователя уже есть права на чтение, заполнение и очистку таблиц, а также на использование последовательностей для `id`.

8. Добавьте страну, самолёты в воздушном пространстве которой хотите отслеживать. Название страны используется для поиска её координат через OpenStreetMap.

   ```sql
   INSERT INTO countries (name) VALUES ('Germany');
   \q
   ```

   Таблица `planes` заполняется автоматически при вызове методов класса `DBManager`.

9. Настройте доступ к API OpenSky Network:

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

10. Создайте файл `.env` в корневой папке проекта на основе `.env.example`:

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

## Использование:
Вызывайте методы класса ```DBManager``` для получения информации

## Документация:
### В пакете ```src``` лежат модули кода:

```connect_class.py```
Содержит класс AeroplanesAPI, его методы и данные

```DBManager_class.py```
Содержит класс DBManager, его методы и данные

