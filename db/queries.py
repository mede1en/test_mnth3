# C-R-U-D

tasks_table = """
CREATE TABLE  IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task TEXT NOT NULL,
    completed BOOLEAN DEFAULT 0

    )
"""
read_tasks_by_complated = """       
SELECT id, task, completed FROM tasks WHERE completed = ?
"""

read_tasks = """       
SELECT id, task, completed FROM tasks 
"""

update_task = """
UPDATE tasks SET task = ? WHERE id = ?
"""

delete_task = """
DELETE FROM tasks WHERE id = ?
"""

insert_task = """
INSERT INTO tasks (task) VALUES (?)
"""