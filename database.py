import sqlite3

def create_database():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    user_id INTEGER UNIQUE,
    name TEXT,
    username TEXT)
    """)

    conn.commit()
    conn.close()

create_database()
print("База данных создана")



def add_user(user_id,name,username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("""
    INSERT OR IGNORE INTO users (user_id,name,username) VALUES (?,?,?)""",(user_id, name, username))
    conn.commit()
    conn.close()
def get_all_users():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    conn.close()
    return users

print(get_all_users())