# PostgreSQL users

Консольное приложение подключается к PostgreSQL и выводит строки из таблицы
`public.users`.

## Требования

- Python 3.10 или новее
- PostgreSQL с базой `test` и таблицей `public.users`

## Установка

Создайте и активируйте виртуальное окружение в Windows:

```cmd
python -m venv .venv
.venv\Scripts\activate
```

Установите зависимости:

```cmd
python -m pip install -r requirements.txt
```

## Настройка

Скопируйте `.env.example` в `.env` и укажите действующий пароль пользователя
PostgreSQL:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=test
DB_USER=user
DB_PASSWORD=your_password
```

Файл `.env` не добавляется в Git, так как содержит секреты.

## Запуск

```cmd
python main.py
```

Пример вывода:

```text
(1, 'Анна', 20)
(2, 'Иван', 25)
(3, 'Мария', 30)
```
