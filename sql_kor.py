import sqlite3
import uuid
import json

con = sqlite3.connect("for_st_test1.db")
c = con.cursor()

c.execute("""CREATE TABLE IF NOT EXISTS std_kor_test2(
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    cok TEXT NOT NULL,
    kor TEXT NOT NULL)""")

def get_kor(kok):
    c.execute("""SELECT kor FROM std_kor_test2 WHERE cok=?""", (kok,))
    return c.fetchone()

def add_kor(cok):
    print(cok)
    c.execute("""INSERT INTO std_kor_test2(cok, kor) VALUES (?, ?)""", (cok, "-",))
    con.commit()
    print("success")
    return cok

def add_block_kor(cok, id):
    c.execute("SELECT kor FROM std_kor_test2 WHERE cok = ?", (cok,))
    if c.fetchone()[0] == "-":
        res=[]
        res.append(id)
        res = json.dumps(res, ensure_ascii=False)
        c.execute("""UPDATE std_kor_test2 SET kor=? WHERE cok=?""", (res, cok,))
        con.commit()
        return True
    else:
        c.execute("SELECT kor FROM std_kor_test1 WHERE cok = ?", (cok,))
        new_kor = json.loads(c.fetchone()[0])
        new_kor.append(id)
        new_kor = json.dumps(new_kor, ensure_ascii=False)
        c.execute("""UPDATE std_kor_test2 SET kor=? WHERE cok=?""", (id, new_kor,))
        con.commit()
        return True