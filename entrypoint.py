import os
import sqlite3
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "sql_learning.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "database_schema.sql")

def init_db():
    if not os.path.exists(SCHEMA_PATH):
        print("Fehler: database_schema.sql nicht gefunden.", file=sys.stderr)
        return 2
    if os.path.exists(DB_PATH):
        try:
            os.remove(DB_PATH)
        except Exception:
            pass
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        sql = f.read()
    conn = sqlite3.connect(DB_PATH)
    try:
        conn.executescript(sql)
        conn.commit()
    finally:
        conn.close()
    print(f"Datenbank initialisiert: {DB_PATH}")
    return 0

def main():
    rc = init_db()
    if rc != 0:
        sys.exit(rc)
    # Starte das interaktive Lernprogramm als Subprozess; falls es endet,
    # öffne eine interaktive Shell, damit der Container eingabefähig bleibt.
    try:
        import subprocess
        subprocess.call([sys.executable, os.path.join(BASE_DIR, "sql_learning.py")])
    except Exception:
        pass
    # Fallback: starte eine Shell
    try:
        os.execv("/bin/sh", ["sh"])
    except Exception:
        # letzter Versuch: windows-style shell
        os.execv(sys.executable, [sys.executable, "-c", "import code; code.interact()"])

if __name__ == "__main__":
    main()
