import sqlite3
import uuid
from multiprocessing.pool import worker
import json


from str_coc import test_std, add_coc

con = sqlite3.connect("for_st_test7.db")
c = con.cursor()

c.execute("""CREATE TABLE IF NOT EXISTS std_test(
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    type TEXT NOT NULL,
    cok TEXT NOT NULL,
    url TEXT NOT NULL,
    worker TEXT NOT NULL,
    password TEXT NOT NULL)""")

c.execute("""CREATE TABLE IF NOT EXISTS std_port_test(
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    kok TEXT NOT NULL,
    block_opt TEXT NOT NULL,
    func Text NOT NULL)""")

def add_std(name, password, amount, url, worker):
    c.execute("SELECT * FROM std_test WHERE name = ?", (name,))
    if c.fetchone():
       return False
    kok = str(uuid.uuid4())
    if test_std(kok) == False:
        c.execute("INSERT INTO std_test(name, type, cok, url, worker, password) VALUES (?, ?, ?, ?, ?, ?)", (name , amount, kok, url, worker, password))
        add_coc(kok)
        con.commit()
        return kok

def login(username, password):
    c.execute("SELECT cok FROM std_test WHERE name = ? AND password = ?", (username, password))
    row = c.fetchone()
    if row:
        return row
    else:
        return False

def auto_login(kok):
    c.execute("SELECT * FROM std_test WHERE cok = ?", (kok,))
    row = c.fetchone()
    if row:
        return True
    else:
        return False

def get_std():
    c.execute("SELECT * FROM std_test WHERE type = 'std'")
    result = []
    for row in c.fetchall():
        result.append({"ID" : row[0], "Name": row[1], "Type": row[2], "url": row[4], "worker": row[5]})
    return result

def get_typ(kok):
    c.execute("SELECT type FROM std_test WHERE cok = ?", (kok,))
    row = c.fetchone()
    return row

def get_name(kok):
    c.execute("SELECT name FROM std_test WHERE cok = ?", (kok,))
    row = c.fetchone()
    if row:
        return row[0]
    return "def"


def add_block_def_def(name, opt, kok, func):
    c.execute('INSERT INTO std_port_test(name, kok, block_opt, func) VALUES (?, ?, ?, ?)', (name, kok, opt, func,))
    con.commit()
    return True

def get_blocks_def_def(id):
    c.execute("SELECT name, cok, url, worker FROM std_test WHERE ID = ?", (id,))
    row= c.fetchone()
    if row:
        name = row[0]
        worker = row[3]
        kok = row[1]
        url = row[2]
        c.execute("SELECT * FROM std_port_test WHERE kok = ?", (kok,))
        result = []
        for row in c.fetchall():
            result.append({"ID": row[0], "Name": row[1], "opt": row[3], "func": json.loads(row[4])})
        return result, url, name, worker, kok
    return False, False

def get_koky(id):
    c.execute("SELECT cok FROM std_test WHERE ID = ?", (id,))
    row = c.fetchone()
    if row:
        return row[0]

def get_id(id):
    result = []
    for i in id:
        c.execute("SELECT * FROM std_test WHERE ID = ?", (i,))
        row = c.fetchone()
        print(row)
        if row:
            result.append({"ID" : row[0], "Name": row[1], "Type": row[2], "url": row[4], "worker": row[5]})
    return result

def get_project(id):
    result = []
    c.execute("SELECT * FROM std_port_test WHERE ID = ?", (id,))
    row = c.fetchone()
    print(row)
    if row:
        return {"ID": row[0], "Name": row[1], "opt": row[3], "func": json.loads(row[4])}