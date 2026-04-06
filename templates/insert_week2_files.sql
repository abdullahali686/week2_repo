-- Use your database
\c training_db;

-- Create table if not exists
CREATE TABLE IF NOT EXISTS week2_files (
    id SERIAL PRIMARY KEY,
    filename VARCHAR(255),
    content TEXT,
    size INT,
    modified_date TIMESTAMP
);

-- Insert example data
INSERT INTO week2_files (filename, content, size, modified_date)
VALUES ('example.txt', 'Hello from VS Code', 20, '2026-04-01 12:30');