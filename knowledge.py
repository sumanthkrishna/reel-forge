import sqlite3
from pathlib import Path
def connect(root=Path("library")):
    root.mkdir(exist_ok=True)
    db=sqlite3.connect(root/"knowledge.db")
    db.execute("CREATE TABLE IF NOT EXISTS documents (name TEXT PRIMARY KEY, body TEXT NOT NULL)")
    return db
def index(root=Path("library")):
    with connect(root) as db:
        db.execute("DELETE FROM documents")
        for f in root.iterdir():
            if f.is_file() and f.name.endswith((".transcript.txt",".ocr.txt",".insight.json")):
                db.execute("INSERT INTO documents VALUES (?,?)",(f.name,f.read_text(encoding="utf-8")))
def search(query,root=Path("library")):
    with connect(root) as db:
        return db.execute("SELECT name,body FROM documents WHERE instr(lower(body),lower(?))>0 ORDER BY name LIMIT 100",(query,)).fetchall()
if __name__=="__main__":
    import sys
    index()
    for name,body in search(" ".join(sys.argv[1:])): print(name,body[:300])
