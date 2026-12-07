import argparse, sqlite3
from pathlib import Path
p=argparse.ArgumentParser(); sub=p.add_subparsers(dest='action',required=True)
a=sub.add_parser('add'); a.add_argument('title'); sub.add_parser('list'); c=sub.add_parser('close'); c.add_argument('id',type=int)
a=p.parse_args()
with sqlite3.connect(Path(__file__).with_name('tickets.db')) as db:
    db.execute("CREATE TABLE IF NOT EXISTS tickets(id INTEGER PRIMARY KEY,title TEXT NOT NULL,status TEXT DEFAULT 'open')")
    if a.action=='add': print(db.execute('INSERT INTO tickets(title) VALUES (?)',(a.title,)).lastrowid)
    elif a.action=='close': print('Updated:',db.execute("UPDATE tickets SET status='closed' WHERE id=?",(a.id,)).rowcount)
    else:
        for row in db.execute('SELECT * FROM tickets ORDER BY id'): print(*row,sep=' | ')
