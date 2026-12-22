-- 1. Отримати всі завдання певного користувача (за user_id = 1)
SELECT *
FROM tasks
WHERE user_id = 1;

-- 2. Вибрати завдання за певним статусом ('new') через підзапит
SELECT *
FROM tasks
WHERE status_id = (
    SELECT id FROM status WHERE name = 'new'
);

-- 3. Оновити статус конкретного завдання (наприклад, id = 1 на 'in progress')
UPDATE tasks
SET status_id = (
    SELECT id FROM status WHERE name = 'in progress'
)
WHERE id = 1;

-- 4. Отримати список користувачів, які не мають жодного завдання
SELECT *
FROM users
WHERE id NOT IN (
    SELECT DISTINCT user_id FROM tasks WHERE user_id IS NOT NULL
);

-- 5. Додати нове завдання для конкретного користувача
INSERT INTO tasks (title, description, status_id, user_id)
VALUES (
    'Вивчити SQL JOINs',
    'Розібратися з різницею між INNER JOIN та LEFT JOIN',
    (SELECT id FROM status WHERE name = 'new'),
    1
);

-- 6. Отримати всі завдання, які ще не завершено (статус не 'completed')
SELECT *
FROM tasks
WHERE status_id != (
    SELECT id FROM status WHERE name = 'completed'
);

-- 7. Видалити конкретне завдання (за id = 1)
DELETE FROM tasks
WHERE id = 1;

-- 8. Знайти користувачів з певною електронною поштою (через LIKE)
SELECT *
FROM users
WHERE email LIKE '%@example.com';

-- 9. Оновити ім'я користувача (за id = 1)
UPDATE users
SET fullname = 'Олександр Коваленко'
WHERE id = 1;

-- 10. Отримати кількість завдань для кожного статусу
SELECT s.name AS status_name, COUNT(t.id) AS task_count
FROM status s
LEFT JOIN tasks t ON s.id = t.status_id
GROUP BY s.id, s.name;

-- 11. Отримати завдання, призначені користувачам із певним доменом пошти
SELECT t.id, t.title, t.description, u.fullname, u.email
FROM tasks t
JOIN users u ON t.user_id = u.id
WHERE u.email LIKE '%@example.com';

-- 12. Отримати список завдань, що не мають опису
SELECT *
FROM tasks
WHERE description IS NULL OR description = '';

-- 13. Вибрати користувачів та їхні завдання у статусі 'in progress' (INNER JOIN)
SELECT u.fullname, t.title, s.name AS status_name
FROM users u
INNER JOIN tasks t ON u.id = t.user_id
INNER JOIN status s ON t.status_id = s.id
WHERE s.name = 'in progress';

-- 14. Отримати користувачів та кількість їхніх завдань (LEFT JOIN + GROUP BY)
SELECT u.id, u.fullname, COUNT(t.id) AS task_count
FROM users u
LEFT JOIN tasks t ON u.id = t.user_id
GROUP BY u.id, u.fullname;