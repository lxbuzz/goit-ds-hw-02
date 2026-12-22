import sqlite3

DB_NAME = "tasks.db"
SQL_FILE = "queries.sql"
OUTPUT_FILE = "results.txt"


def run_queries():
    with open(SQL_FILE, "r", encoding="utf-8") as f:
        sql_script = f.read()

    queries = [q.strip() for q in sql_script.split(";") if q.strip()]

    with sqlite3.connect(DB_NAME) as con, open(OUTPUT_FILE, "w", encoding="utf-8") as out:
        cur = con.cursor()
        cur.execute("PRAGMA foreign_keys = ON;")

        def log(text=""):
            print(text)
            out.write(text + "\n")

        for i, query in enumerate(queries, start=1):
            log(f"\n{'=' * 50}")
            log(f"Запит #{i}:")
            log(query)
            log("-" * 50)

            try:
                cur.execute(query)

                if cur.description:
                    columns = [desc[0] for desc in cur.description]
                    rows = cur.fetchall()
                    log(f"Колонки: {columns}")
                    if rows:
                        for row in rows:
                            log(str(row))
                    else:
                        log("(Немає результатів)")
                else:
                    con.commit()
                    log(f"Виконано успішно. Змінено рядків: {cur.rowcount}")

            except sqlite3.Error as e:
                log(f"Помилка SQLite: {e}")

    print(f"\nГотово! Результати збережено у файл '{OUTPUT_FILE}' (UTF-8).")


if __name__ == "__main__":
    run_queries()