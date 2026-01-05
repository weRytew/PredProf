import sqlite3

def AddUser(username, password, who=None):
    dataBase = sqlite3.connect("mydb.sql")
    cursor = dataBase.cursor()
    cursor.execute("INSERT INTO users (username, password, who) VALUES (?, ?, ?)", (username, password, who))
    dataBase.commit()
    dataBase.close()

def ChekUserEnter(username, password):
    dataBase = sqlite3.connect("mydb.sql")
    cursor = dataBase.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
    dataUsers = cursor.fetchall()
    if dataUsers is not None:
        return True
    elif dataUsers is None:
        return False

def ChekUserCreat(username):
    dataBase = sqlite3.connect("mydb.sql")
    cursor = dataBase.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username,))
    dataUsers2 = cursor.fetchall()
    if dataUsers2 is not None:
        return False
    elif dataUsers2 is None:
        return False

def findUser(username, password, where):
    dataBase = sqlite3.connect("mydb.sql")
    cursor = dataBase.cursor()
    cursor.execute(f"SELECT * FROM {where} WHERE username = ?, password = ?", (username, password))
    dataUsers = cursor.fetchall()
    if dataUsers is not None:
        return True
    return False

def Start():
    dataBase = sqlite3.connect("mydb.sql")
    cursor = dataBase.cursor()

    cursor.execute("""CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT, who TEXT)""")
    cursor.execute("""CREATE TABLE IF NOT EXISTS eaters (username TEXT, password TEXT, attendance TEXT, allergens TEXT)""")
    cursor.execute("""CREATE TABLE IF NOT EXISTS admins (username TEXT, password TEXT)""")
    cursor.execute("""CREATE TABLE IF NOT EXISTS cooks (username TEXT, password TEXT)""")

    dataBase.commit()
    dataBase.close()

def ChekAddUers(username, password, who=None):
    dataBase = sqlite3.connect("mydb.sql")
    cursor = dataBase.cursor()
    cursor.execute("INSERT INTO users (username, password, who) VALUES (?, ?, ?)", (username, password, who))
    dataBase.commit()
    dataBase.close()