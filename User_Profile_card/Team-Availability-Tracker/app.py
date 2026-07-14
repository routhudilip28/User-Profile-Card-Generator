from flask import Flask, render_template, redirect
import sqlite3

app = Flask(__name__)

def init_db():

    conn = sqlite3.connect('team.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS team (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            available INTEGER
        )
    ''')

    cursor.execute("SELECT COUNT(*) FROM team")

    if cursor.fetchone()[0] == 0:

        members = [
            ('Alice', 1),
            ('Bob', 0),
            ('Charlie', 1)
        ]

        cursor.executemany(
            "INSERT INTO team (name, available) VALUES (?, ?)",
            members
        )

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():

    conn = sqlite3.connect('team.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM team")

    members = cursor.fetchall()

    conn.close()

    return render_template(
        'index.html',
        members=members
    )

@app.route('/toggle/<int:id>')
def toggle(id):

    conn = sqlite3.connect('team.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT available FROM team WHERE id=?",
        (id,)
    )

    current = cursor.fetchone()[0]

    new_status = 0 if current == 1 else 1

    cursor.execute(
        "UPDATE team SET available=? WHERE id=?",
        (new_status, id)
    )

    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)