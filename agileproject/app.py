from flask import Flask, render_template_string, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)

DB_NAME = "tasks.db"

# إنشاء قاعدة البيانات وجداولها لو مش موجودة
def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT,
                    due_date TEXT,
                    is_completed INTEGER DEFAULT 0
                )''')
    conn.commit()
    conn.close()

init_db()

# HTML محسّن
html_template = """
<!DOCTYPE html>
<html lang="ar">
<head>
    <meta charset="utf-8">
    <title>قائمة المهام</title>
    <style>
        body { font-family: Tahoma, Arial; background: #f0f4f8; padding: 20px; direction: rtl; }
        h1 { color: #444; text-align: center; }
        form { margin: 20px auto; text-align: center; }
        input[type="text"], input[type="date"] { padding: 10px; width: 250px; border: 1px solid #ccc; border-radius: 5px; margin: 5px; }
        button { padding: 10px 15px; background: #4CAF50; color: white; border: none; border-radius: 5px; cursor: pointer; margin:5px; }
        button:hover { background: #45a049; }
        ul { list-style: none; padding: 0; max-width: 600px; margin: auto; }
        li { background: white; padding: 10px; margin: 5px 0; border-radius: 5px; display: flex; justify-content: space-between; align-items: center; }
        a { text-decoration: none; font-weight: bold; margin-left: 10px; }
        .done { text-decoration: line-through; color: gray; }
    </style>
</head>
<body>
    <h1>📝TO DO LIST </h1>
    <form method="POST" action="/add">
        <input type="text" name="title" placeholder="عنوان المهمة" required>
        <input type="text" name="description" placeholder="الوصف">
        <input type="date" name="due_date">
        <button type="submit">إضافة</button>
    </form>
    <ul>
        {% for task in tasks %}
            <li class="{{ 'done' if task[4] else '' }}">
                <div>
                    <strong>{{ task[1] }}</strong> - {{ task[2] or 'لا يوجد وصف' }} - {{ task[3] or 'لا يوجد تاريخ' }}
                </div>
                <div>
                    {% if not task[4] %}
                        <a href="/mark_done/{{ task[0] }}">✅</a>
                    {% endif %}
                    <a href="/edit/{{ task[0] }}">✏️</a>
                    <a href="/delete/{{ task[0] }}">❌</a>
                </div>
            </li>
        {% endfor %}
    </ul>
   <footer style="text-align:center; margin-top:20px; font-weight:bold; color:#555; font-size:24px;">
    البشمهندس حوده
    </footer>
</body>

</html>
"""

# جلب المهام من قاعدة البيانات
def get_tasks():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT * FROM tasks ORDER BY id DESC")
    data = c.fetchall()
    conn.close()
    return data

# الصفحة الرئيسية
@app.route("/")
def home():
    tasks = get_tasks()
    return render_template_string(html_template, tasks=tasks)

# إضافة مهمة
@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title")
    description = request.form.get("description")
    due_date = request.form.get("due_date")
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO tasks (title, description, due_date) VALUES (?, ?, ?)",
              (title, description, due_date))
    conn.commit()
    conn.close()
    return redirect("/")

# حذف مهمة
@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    conn.commit()
    conn.close()
    return redirect("/")

# تعديل مهمة
@app.route("/edit/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    if request.method == "POST":
        title = request.form.get("title")
        description = request.form.get("description")
        due_date = request.form.get("due_date")
        c.execute("UPDATE tasks SET title=?, description=?, due_date=? WHERE id=?",
                  (title, description, due_date, task_id))
        conn.commit()
        conn.close()
        return redirect("/")
    else:
        c.execute("SELECT * FROM tasks WHERE id=?", (task_id,))
        task = c.fetchone()
        conn.close()
        edit_html = """
        <!DOCTYPE html>
        <html lang="ar">
        <head>
            <meta charset="utf-8">
            <title>تعديل المهمة</title>
            <style>
                body { font-family: Tahoma, Arial; background: #f0f4f8; padding: 20px; direction: rtl; text-align:center;}
                input[type="text"], input[type="date"] { padding: 10px; width: 250px; border: 1px solid #ccc; border-radius: 5px; margin: 5px; }
                button { padding: 10px 15px; background: #4CAF50; color: white; border: none; border-radius: 5px; cursor: pointer; margin:5px; }
                button:hover { background: #45a049; }
            </style>
        </head>
        <body>
            <h1>✏️ تعديل المهمة</h1>
            <form method="POST">
                <input type="text" name="title" value="{{ task[1] }}" required>
                <input type="text" name="description" value="{{ task[2] or '' }}">
                <input type="date" name="due_date" value="{{ task[3] or '' }}">
                <button type="submit">حفظ</button>
            </form>
        </body>
        </html>
        """
        return render_template_string(edit_html, task=task)

# تعليم المهمة كمكتملة
@app.route("/mark_done/<int:task_id>")
def mark_done(task_id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("UPDATE tasks SET is_completed=1 WHERE id=?", (task_id,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
