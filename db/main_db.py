import config 
import sqlite3
from db import queries


def create_tables():
    conn = sqlite3.connect(config.db_path)
    cursor = conn.cursor()

    cursor.execute(queries.tasks_table)

    conn.commit()
    conn.close()

def add_new_task(name):
    conn = sqlite3.connect(config.db_path)
    cursor = conn.cursor()

    cursor.execute(queries.insert_task, (name,))

    conn.commit()
    task_id = cursor.lastrowid

    conn.close()
    return task_id

def clear_completed():
    conn = sqlite3.connect(config.db_path)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM tasks WHERE completed = 1")
    conn.commit()
    conn.close()

def delete_task(id):
    conn = sqlite3.connect(config.db_path)
    cursor = conn.cursor()

    cursor.execute(queries.delete_task, (id,))

    conn.commit()
    conn.close()

def get_all_tasks():
    conn = sqlite3.connect(config.db_path)
    cursor = conn.cursor()

    tasks = cursor.execute(queries.read_tasks).fetchall()

    conn.close()
    return tasks

def edit_task(task_id, new_value):
    conn = sqlite3.connect(config.db_path)
    cursor = conn.cursor()
    cursor.execute("UPDATE tasks SET task = ? WHERE id = ?", (new_value, task_id))
    conn.commit()
    conn.close()

def complete_task(task_id, is_completed=True):
    conn = sqlite3.connect(config.db_path)
    cursor = conn.cursor()
    cursor.execute("UPDATE tasks SET completed = ? WHERE id = ?", (int(is_completed), task_id))
    conn.commit()
    conn.close()

def get_tasks_by_filter(filter): 
    conn = sqlite3.connect(config.db_path)
    cursor = conn.cursor()

    cursor.execute(queries.read_tasks_by_complated, (filter,))
    results = cursor.fetchall()
    conn.close()

    return results 