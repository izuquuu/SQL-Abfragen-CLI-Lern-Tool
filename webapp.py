import os
import sqlite3
from flask import Flask, render_template, g, abort, request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LEARNING_DB_PATH = os.path.join(BASE_DIR, "sql_learning.db")
CUSTOM_DB_PATH = os.path.join(BASE_DIR, "custom.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "database_schema.sql")

def init_db_if_missing():
    if os.path.exists(LEARNING_DB_PATH):
        return
    if not os.path.exists(SCHEMA_PATH):
        raise RuntimeError("database_schema.sql nicht gefunden")
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        sql = f.read()
    conn = sqlite3.connect(LEARNING_DB_PATH)
    try:
        conn.executescript(sql)
        conn.commit()
    finally:
        conn.close()
    # Custom DB initialisieren (leer)
    if not os.path.exists(CUSTOM_DB_PATH):
        conn = sqlite3.connect(CUSTOM_DB_PATH)
        conn.close()

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db_mode = request.args.get('db', 'learning')
        db_path = LEARNING_DB_PATH if db_mode == 'learning' else CUSTOM_DB_PATH
        db = g._database = sqlite3.connect(db_path)
        db.row_factory = sqlite3.Row
        g._db_mode = db_mode
    return db

app = Flask(__name__)

# Stelle sicher, dass die Datenbank vorhanden ist (einmal beim Start)
try:
    init_db_if_missing()
except Exception:
    # Bei Problemen weiter starten; Fehler werden beim Zugriff sichtbar
    pass

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route('/')
def index():
    db = get_db()
    db_mode = getattr(g, '_db_mode', 'learning')
    # Build schema: tables, columns, foreign keys
    cur = db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name;")
    tables = [r['name'] for r in cur.fetchall()]

    schema = []
    for t in tables:
        # columns
        cur = db.execute(f"PRAGMA table_info('{t}')")
        cols = [dict(cid=r[0], name=r[1], type=r[2], notnull=bool(r[3]), dflt_value=r[4], pk=bool(r[5])) for r in cur.fetchall()]
        # foreign keys
        cur = db.execute(f"PRAGMA foreign_key_list('{t}')")
        fks = []
        for r in cur.fetchall():
            # r: (id,seq,table,from,to,on_update,on_delete,match)
            fks.append({'table': r[2], 'from': r[3], 'to': r[4]})

        schema.append({'name': t, 'columns': cols, 'fks': fks})

    return render_template('index.html', schema=schema, db_mode=db_mode)

@app.route('/table/<table_name>')
def show_table(table_name):
    db = get_db()
    db_mode = getattr(g, '_db_mode', 'learning')
    # validate table exists
    cur = db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name=?;", (table_name,))
    row = cur.fetchone()
    if not row:
        abort(404)
    # get columns
    cur = db.execute(f"PRAGMA table_info('{table_name}')")
    cols = [r['name'] for r in cur.fetchall()]
    # get rows (limit to 500)
    cur = db.execute(f"SELECT * FROM '{table_name}' LIMIT 500")
    rows = cur.fetchall()
    return render_template('table.html', table=table_name, columns=cols, rows=rows, db_mode=db_mode)

if __name__ == '__main__':
    init_db_if_missing()
    app.run(host='0.0.0.0', port=5000)
