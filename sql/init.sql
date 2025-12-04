CREATE TABLE IF NOT EXISTS notes (
    id SERIAL PRIMARY KEY,
    text VARCHAR(255)
);

INSERT INTO notes (text) VALUES
    ('Перший запис'),
    ('Другий запис');
