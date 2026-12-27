import sqlite3
import json

con = sqlite3.connect("for_st_chet_test5.db")
c = con.cursor()

c.execute("""CREATE TABLE IF NOT EXISTS std_chat(
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    textt TEXT NOT NULL,
    koy TEXT NOT NULL)""")

def test_chat(koky):
    print(koky)
    c.execute("""SELECT ID FROM std_chat WHERE koy = ?""", (json.dumps(koky, ensure_ascii=False),))
    row = c.fetchone()
    print(row)
    if row:
        return row[0]
    else:
        result = [koky[1], koky[0]]
        c.execute("""SELECT ID FROM std_chat WHERE koy = ?""", (json.dumps(result, ensure_ascii=False),))
        row = c.fetchone()
        print(row)
        if row:
            return row[0]
        return False

def add_chat(koky, name):
    print("sozdau chat")
    print(koky)
    c.execute("""INSERT INTO std_chat(name,textt,koy) VALUES(?,?,?)""", (name , json.dumps([{"def":"начните общение"}], ensure_ascii=False), json.dumps(koky, ensure_ascii=False)))
    con.commit()
    return c.lastrowid

def send_mes(chat_id, text, koky):
    c.execute("SELECT textt FROM std_chat WHERE ID = ?", (chat_id,))
    res = json.loads(c.fetchone()[0])
    res.append({koky:text})
    res = json.dumps(res, ensure_ascii=False)
    c.execute("""UPDATE std_chat SET textt = ? WHERE ID = ?""", (res, chat_id,))
    con.commit()
    return True

def get_chat(chat_id):
    c.execute("SELECT textt FROM std_chat WHERE ID = ?", (chat_id,))
    res = json.loads(c.fetchone()[0])
    return res

def get_chats(kok):
    result = []
    c.execute("SELECT ID, name, koy FROM std_chat")
    res = c.fetchall()
    for row in res:
        if kok == json.loads(row[2])[0]:
            print("1")
            result.append({"ID": row[0], "Name": row[1], "koky": json.loads(row[2])[1]})
        elif kok == json.loads(row[2])[1]:
            print("2")
            result.append({"ID": row[0], "Name": row[1], "koky": json.loads(row[2])[0]})
        else:
            continue
    return result