import sqlite3

# что-то с пользователями
def AddUser(username, password, tel):
    dataBase = sqlite3.connect("mydb.sql")
    cursor = dataBase.cursor()
    cursor.execute("INSERT INTO users (username, password, tel) VALUES (?, ?, ?)", (username, password, tel))
    dataBase.commit()
    dataBase.close()

def AddEaters(username, password, tel):
    dataBase = sqlite3.connect("mydb.sql")
    cursor = dataBase.cursor()
    cursor.execute("INSERT INTO eaters (username, password, tel) VALUES (?, ?, ?)", (username, password, tel))
    dataBase.commit()
    dataBase.close()

# def ChekUserEnter(username, password):
#     dataBase = sqlite3.connect("mydb.sql")
#     cursor = dataBase.cursor()
#     cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
#     dataUsers = cursor.fetchall()
#     if dataUsers != []:
#         return True
#     return False

def ChekUserCreat(username, where):
    dataBase = sqlite3.connect("mydb.sql")
    cursor = dataBase.cursor()
    cursor.execute(f"SELECT * FROM {where} WHERE username = ?", (username,))
    dataUsers = cursor.fetchall()
    if dataUsers != []:
        return True
    return False

def AddCookAndAdmin(username, password, where):
    dataBase = sqlite3.connect("mydb.sql")
    cursor = dataBase.cursor()
    cursor.execute(f"DELETE FROM {where} WHERE username = ? AND password = ?", (username, password))
    cursor.execute(f"INSERT INTO {where} (username, password) VALUES (?, ?)", (username, password))
    dataBase.commit()
    dataBase.close()

def findUser(username, password, where):
    dataBase = sqlite3.connect("mydb.sql")
    cursor = dataBase.cursor()
    cursor.execute(f"SELECT * FROM {where} WHERE username = ? AND password = ?", (username, password))
    dataUsers = cursor.fetchall()
    if dataUsers != []:
        return True
    return False

# что-то с меню
def getData(what):
    dataBase = sqlite3.connect("mydb.sql")
    cursor = dataBase.cursor()
    cursor.execute(f"SELECT * FROM {what}")
    dataMenu = cursor.fetchall()
    return dataMenu

def AddFood(day, meal, food, cost, col):
    dataBase = sqlite3.connect("mydb.sql")
    cursor = dataBase.cursor()
    cursor.execute(f"SELECT * FROM manuOnweek WHERE day = ? AND meal = ?", (day, meal))
    dataMenu = cursor.fetchall()
    if dataMenu == []:
        cursor.execute("INSERT INTO manuOnweek (day, meal, food, cost, col) VALUES (?, ?, ?, ?, ?)",
                       (day, meal, food, cost, col))
        dataBase.commit()
        dataBase.close()
        return True  # добавлено
    return False # уже существует

def ChengFood(day, meal, food, cost, col):
    dataBase = sqlite3.connect("mydb.sql")
    cursor = dataBase.cursor()
    cursor.execute(f"SELECT * FROM manuOnweek WHERE day = ? AND meal = ?", (day, meal))
    dataMenu = cursor.fetchall()
    if dataMenu != []:
        cursor.execute("DELETE FROM manuOnweek WHERE day = ? AND meal = ?", (day, meal))
        cursor.execute("INSERT INTO manuOnweek (day, meal, food, cost, col) VALUES (?, ?, ?, ?, ?)",
                       (day, meal, food, cost, col))
        dataBase.commit()
        dataBase.close()
        return True  # изменено
    return False # не существует

def Start():
    dataBase = sqlite3.connect("mydb.sql")
    cursor = dataBase.cursor()

    cursor.execute("""CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT, tel TEXT)""")
    cursor.execute("""CREATE TABLE IF NOT EXISTS eaters (username TEXT, password TEXT, tel TEXT, attendance TEXT, allergens TEXT, payment TEXT, balans TEXT)""")
    cursor.execute("""CREATE TABLE IF NOT EXISTS admins (username TEXT, password TEXT)""")
    cursor.execute("""CREATE TABLE IF NOT EXISTS cooks (username TEXT, password TEXT)""")
    cursor.execute("""CREATE TABLE IF NOT EXISTS manuOnweek (day TEXT, meal TEXT ,food TEXT, cost TEXT, col INTEGER)""")
    cursor.execute("""CREATE TABLE IF NOT EXISTS purchaseRequests (status INTEGER, value TEXT)""")

    dataBase.commit()
    dataBase.close()