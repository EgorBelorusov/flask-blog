import sqlite3


DB_NAME = "blog.db"

def init_db():
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            surname TEXT NOT NULL,
            name TEXT NOT NULL,
            patronymic TEXT,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    cursor.execute("""
            CREATE TABLE IF NOT EXISTS posts(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                author_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                text TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (author_id) REFERENCES users(id)
            )
            """)
    connection.commit()
    connection.close()






def get_posts():
    connection = sqlite3.connect(DB_NAME)
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()
    cursor.execute("SELECT posts.id, posts.author_id, posts.title, posts.text, posts.created_at, users.name AS author_name, users.surname AS author_surname FROM posts JOIN users ON users.id = posts.author_id ORDER BY posts.id DESC")
    posts = cursor.fetchall()
    connection.close()

    return posts





def get_post(post_id):
    connection = sqlite3.connect(DB_NAME)
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()
    cursor.execute("SELECT posts.id, posts.author_id, posts.title, posts.text, posts.created_at, users.name AS author_name, users.surname AS author_surname FROM posts JOIN users ON users.id = posts.author_id  WHERE posts.id = ?", (post_id,))
    post = cursor.fetchone()
    connection.close()

    return post





def update_post(post_id, text, title):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()
    cursor.execute("UPDATE posts SET title = ?, text = ? WHERE id = ?", (title, text, post_id))
    connection.commit()
    connection.close()





def get_user_by_email(email):
    connection = sqlite3.connect(DB_NAME)
    connection.row_factory = sqlite3.Row

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM users WHERE email=?", (email,))
        user = cursor.fetchone()

        if user is None:
            return None

        return user


    finally:
        connection.close()







def add_post(title, text, author):
    if title:
        connection = sqlite3.connect(DB_NAME)
        cursor = connection.cursor()
        cursor.execute("INSERT INTO posts (author_id, title, text) VALUES (?, ?, ?)", (author, title, text))
        connection.commit()
        connection.close()





def add_users(surname, name, patronymic, email, password_hash):
    connection = sqlite3.connect(DB_NAME)
    
    try:
        cursor = connection.cursor()
        cursor.execute("INSERT INTO users (surname, name, patronymic, email, password_hash) VALUES (?, ?, ?, ?, ?)", (surname, name, patronymic, email, password_hash))
        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()





def delete_posts(post_id):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()
    cursor.execute("DELETE FROM posts WHERE id = ?", (post_id,))
    connection.commit()
    connection.close()








