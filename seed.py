import sqlite3
from random import choice, randint
from faker import Faker

DB_NAME = "tasks.db"
NUMBER_USERS = 10
NUMBER_TASKS = 25
STATUSES = [("new",), ("in progress",), ("completed",)]


def generate_fake_data(num_users, num_tasks):
    fake = Faker("uk_UA")  # або Faker() для англійських імен

    users = [
        (fake.name(), fake.unique.email())
        for _ in range(num_users)
    ]

    tasks = []
    for _ in range(num_tasks):
        title = fake.sentence(nb_words=4).rstrip(".")
        # Приблизно 20% завдань залишаємо без опису для тестування відповідного запиту
        description = None if randint(1, 5) == 1 else fake.text(max_nb_chars=120)
        status_id = randint(1, len(STATUSES))
        # Залишаємо останнього користувача без завдань (для тестування WHERE NOT IN)
        user_id = randint(1, num_users - 1)
        tasks.append((title, description, status_id, user_id))

    return users, tasks


def insert_data_to_db(users, tasks):
    with sqlite3.connect(DB_NAME) as con:
        cur = con.cursor()
        cur.execute("PRAGMA foreign_keys = ON;")

        # Заповнюємо таблицю статусів
        sql_to_status = "INSERT OR IGNORE INTO status (name) VALUES (?)"
        cur.executemany(sql_to_status, STATUSES)

        # Заповнюємо таблицю користувачів
        sql_to_users = "INSERT OR IGNORE INTO users (fullname, email) VALUES (?, ?)"
        cur.executemany(sql_to_users, users)

        # Заповнюємо таблицю завдань
        sql_to_tasks = """
            INSERT INTO tasks (title, description, status_id, user_id)
            VALUES (?, ?, ?, ?)
        """
        cur.executemany(sql_to_tasks, tasks)

        con.commit()
    print("Базу даних успішно заповнено випадковими даними!")


if __name__ == "__main__":
    fake_users, fake_tasks = generate_fake_data(NUMBER_USERS, NUMBER_TASKS)
    insert_data_to_db(fake_users, fake_tasks)