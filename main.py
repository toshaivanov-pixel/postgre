import os
import sys

import psycopg2
from dotenv import load_dotenv
from psycopg2 import Error


REQUIRED_ENVIRONMENT_VARIABLES = (
    "DB_HOST",
    "DB_PORT",
    "DB_NAME",
    "DB_USER",
    "DB_PASSWORD",
)


def get_connection_settings() -> dict[str, str | int]:
    """Load and validate PostgreSQL connection settings from .env."""
    load_dotenv()

    missing = [name for name in REQUIRED_ENVIRONMENT_VARIABLES if not os.getenv(name)]
    if missing:
        names = ", ".join(missing)
        raise ValueError(f"Отсутствуют обязательные переменные окружения: {names}")

    try:
        port = int(os.environ["DB_PORT"])
    except ValueError as error:
        raise ValueError("DB_PORT должен быть числом.") from error

    return {
        "host": os.environ["DB_HOST"],
        "port": port,
        "dbname": os.environ["DB_NAME"],
        "user": os.environ["DB_USER"],
        "password": os.environ["DB_PASSWORD"],
    }


def main() -> int:
    connection = None

    try:
        # Соединение будет закрыто в finally даже при ошибке запроса.
        connection = psycopg2.connect(**get_connection_settings())

        with connection.cursor() as cursor:
            cursor.execute("SELECT id, name, age FROM public.users ORDER BY id;")
            users = cursor.fetchall()

        for user in users:
            print(user)

    except (Error, ValueError) as error:
        print(f"Ошибка при работе с PostgreSQL: {error}", file=sys.stderr)
        return 1

    finally:
        if connection is not None:
            connection.close()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
