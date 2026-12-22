import sqlite3

DB_NAME = "tasks.db"
SQL_FILE = "create_tables.sql"


def create_db():
    with open(SQL_FILE, "r", encoding="utf-8") as f:
        sql = f.read()

    with sqlite3.connect(DB_NAME) as con:
        cur = con.cursor()
        cur.executescript(sql)
        con.commit()
    print(f"Базу даних '{DB_NAME}' та таблиці успішно створено!")


if __name__ == "__main__":
    create_db()