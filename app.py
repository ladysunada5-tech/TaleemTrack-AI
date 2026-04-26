from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# -----------------------------
# Database Setup
# -----------------------------
def init_db():
    conn = sqlite3.connect('planner.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT NOT NULL,
            hours INTEGER NOT NULL,
            date TEXT NOT NULL,
            status TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# -----------------------------
# AI Suggestion
# -----------------------------
def ai_suggestion(subject, hours):
    if hours <= 1:
        return f"⚡ Quick revision for {subject}"
    elif hours <= 3:
        return f"✍️ Practice + revise {subject}"
    else:
        return f"📚 Deep focus + past papers for {subject}"

# -----------------------------
# Routes
# -----------------------------
@app.route('/')
def home():
    conn = sqlite3.connect('planner.db')
    c = conn.cursor()
    c.execute("SELECT * FROM tasks ORDER BY date ASC")
    tasks = c.fetchall()
    conn.close()

    return render_template('index.html', tasks=tasks, ai=ai_suggestion)

@app.route('/add', methods=['POST'])
def add_task():
    subject = request.form.get('subject')
    hours = request.form.get('hours')
    date = request.form.get('date')

    if not subject or not hours or not date:
        return redirect(url_for('home'))

    conn = sqlite3.connect('planner.db')
    c = conn.cursor()
    c.execute(
        "INSERT INTO tasks (subject, hours, date, status) VALUES (?, ?, ?, ?)",
        (subject, int(hours), date, 'Pending')
    )
    conn.commit()
    conn.close()

    return redirect(url_for('home'))

@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    conn = sqlite3.connect('planner.db')
    c = conn.cursor()
    c.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('home'))

@app.route('/complete/<int:task_id>')
def complete_task(task_id):
    conn = sqlite3.connect('planner.db')
    c = conn.cursor()
    c.execute("UPDATE tasks SET status='Done' WHERE id=?", (task_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('home'))

# -----------------------------
if __name__ == '__main__':
    app.run(debug=True)