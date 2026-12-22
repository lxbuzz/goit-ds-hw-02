

````
# goit-ds-hw-02 — Система управління завданнями (SQLite + Python)

Домашнє завдання №2 з курсу Data Science (GoIT).  
Проєкт реалізує реляційну базу даних системи управління завданнями на базі **SQLite** із використанням **Python** та бібліотеки **Faker** для генерації тестових даних.

## Структура проєкту

```text
goit-ds-hw-02/
├── create_tables.sql   # SQL-скрипт створення таблиць та обмежень
├── create_db.py        # Створення файлу бази даних tasks.db із create_tables.sql
├── seed.py             # Заповнення БД випадковими даними (Faker)
├── queries.sql         # 14 SQL-запитів згідно з умовою завдання
├── run_queries.py      # Виконання запитів із queries.sql та збереження результатів у UTF-8
├── results.txt         # Згенерований файл із результатами виконання всіх запитів
├── requirements.txt    # Залежності проєкту
├── tasks.db            # База даних SQLite (створюється після запуску)
├── .gitignore          # Ігнорування .venv, .vscode та кешу Python
└── README.md           # Опис проєкту та інструкції із запуску
````

## **Схема бази даних**

1. users — користувачі:  
   * id (INTEGER PRIMARY KEY AUTOINCREMENT)  
   * fullname (VARCHAR(100) NOT NULL)  
   * email (VARCHAR(100) UNIQUE NOT NULL)  
2. status — статуси завдань:  
   * id (INTEGER PRIMARY KEY AUTOINCREMENT)  
   * name (VARCHAR(50) UNIQUE NOT NULL) — значення: 'new', 'in progress', 'completed'  
3. tasks — завдання:  
   * id (INTEGER PRIMARY KEY AUTOINCREMENT)  
   * title (VARCHAR(100) NOT NULL)  
   * description (TEXT)  
   * status\_id (INTEGER, FOREIGN KEY → status.id, ON DELETE SET NULL, ON UPDATE CASCADE)  
   * user\_id (INTEGER, FOREIGN KEY → users.id, ON DELETE CASCADE, ON UPDATE CASCADE)

Підтримка зовнішніх ключів і каскадного видалення (ON DELETE CASCADE) активується в усіх скриптах через PRAGMA foreign\_keys \= ON;.

## **Встановлення та запуск**

### **1\. Клонування репозиторію та налаштування віртуального середовища**

```sh
git clone <посилання-на-ваш-репозиторій>
cd goit-ds-hw-02

# Створення та активація .venv
python -m venv .venv

# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate
```

### **2\. Встановлення залежностей**

```sh
pip install -r requirements.txt
```

### **3\. Створення, заповнення БД та виконання запитів**

Запустіть скрипти послідовно:

```sh
python create_db.py     # Створює tasks.db і таблиці
python seed.py          # Заповнює таблиці статусами, користувачами та завданнями
python run_queries.py   # Виконує всі запити з queries.sql, виводить у консоль і зберігає у results.txt (UTF-8)
```

**Примітка:** run\_queries.py записує вивід одразу у results.txt у кодуванні **UTF-8**, щоб уникнути проблем із відображенням кирилиці та апострофів у Windows PowerShell.

## **Реалізовані SQL-запити (**queries.sql**)**

1. Отримати всі завдання певного користувача (user\_id \= 1).  
2. Вибрати завдання за певним статусом ('new') за допомогою підзапиту.  
3. Оновити статус конкретного завдання (id \= 1 → 'in progress').  
4. Отримати список користувачів без жодного завдання (WHERE NOT IN \+ підзапит).  
5. Додати нове завдання для конкретного користувача (INSERT).  
6. Отримати всі незавершені завдання (статус не 'completed').  
7. Видалити конкретне завдання (DELETE за id).  
8. Знайти користувачів за шаблоном електронної пошти (LIKE).  
9. Оновити ім'я користувача (UPDATE).  
10. Отримати кількість завдань для кожного статусу (COUNT, GROUP BY).  
11. Отримати завдання користувачів із певним доменом пошти (JOIN \+ LIKE).  
12. Отримати завдання без опису (IS NULL або порожній рядок).  
13. Вибрати користувачів та їхні завдання у статусі 'in progress' (INNER JOIN).  
14. Отримати користувачів та кількість їхніх завдань (LEFT JOIN \+ GROUP BY).

## **Перевірка каскадного видалення**

```sql
PRAGMA foreign_keys = ON;
DELETE FROM users WHERE id = 2;
SELECT * FROM tasks WHERE user_id = 2; -- очікувано: 0 рядків
```

