"""SQLite storage for fictional identities and audit records."""
import sqlite3, os
from datetime import datetime, timezone
from crypto_engine import make_keypair
DB=os.environ.get('SECUREID_DB_PATH','secureid_demo.sqlite3')
def db():
    con=sqlite3.connect(DB, check_same_thread=False); con.row_factory=sqlite3.Row; return con
def now(): return datetime.now(timezone.utc).isoformat()
def initialize():
    with db() as c:
        c.execute('CREATE TABLE IF NOT EXISTS identities (name TEXT PRIMARY KEY, public_key TEXT NOT NULL, private_key TEXT NOT NULL, status TEXT NOT NULL, created_at TEXT NOT NULL)')
        c.execute('CREATE TABLE IF NOT EXISTS audit (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, event TEXT, outcome TEXT, detail TEXT, timestamp TEXT)')
def record(name,event,outcome,detail=''):
    with db() as c: c.execute('INSERT INTO audit(name,event,outcome,detail,timestamp) VALUES(?,?,?,?,?)',(name,event,outcome,detail,now()))
def register(name):
    name=name.strip()
    if not name: return False,'Please enter a demo identity name.'
    with db() as c:
        if c.execute('SELECT 1 FROM identities WHERE name=?',(name,)).fetchone(): return False,'Name is already registered.'
        private,public=make_keypair()
        c.execute('INSERT INTO identities VALUES(?,?,?,?,?)',(name,public.decode(),private.decode(),'ACTIVE',now()))
    record(name,'REGISTRATION','REGISTERED','Synthetic RSA key pair created')
    return True,'Identity registered.'
def users():
    with db() as c: return [dict(r) for r in c.execute('SELECT name,public_key,status,created_at FROM identities ORDER BY created_at DESC')]
def get_user(name):
    with db() as c: r=c.execute('SELECT * FROM identities WHERE name=?',(name,)).fetchone(); return dict(r) if r else None
def revoke(name):
    with db() as c: c.execute("UPDATE identities SET status='REVOKED' WHERE name=?",(name,))
    record(name,'KEY_LIFECYCLE','REVOKED','Demo key status changed')
def audit_rows(limit=500):
    with db() as c: return [dict(r) for r in c.execute('SELECT * FROM audit ORDER BY id DESC LIMIT ?',(limit,))]
def metrics():
    ev=audit_rows(10000); attempts=[x for x in ev if x['event']=='AUTHENTICATION']
    return {'users':len(users()),'attempts':len(attempts),'verified':sum(x['outcome']=='VERIFIED' for x in attempts),'rejected':sum(x['outcome']=='REJECTED' for x in attempts)}
