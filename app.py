import sqlite3


def fazer_login(usuario, senha):
    conn = sqlite3.connect(":memory:")
    try:
        cursor = conn.cursor()
        cursor.execute("CREATE TABLE users (username TEXT, password TEXT)")
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            ("admin", "admin123"),
        )
        cursor.execute(
            "SELECT 1 FROM users WHERE username = ? AND password = ?",
            (usuario, senha),
        )
        return cursor.fetchone() is not None
    finally:
        conn.close()


if __name__ == "__main__":
    print(fazer_login("admin", "admin123"))
