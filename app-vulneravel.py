import sqlite3

def fazer_login(usuario, senha):
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE users (username TEXT, password TEXT)")
    cursor.execute("INSERT INTO users VALUES ('admin', 'admin123')")

    # Vulnerável: concatenação direta com f-string
    query = f"SELECT * FROM users WHERE username = '{usuario}' AND password = '{senha}'"
    cursor.execute(query)
    resultado = cursor.fetchone()
    conn.close()
    return resultado is not None

if __name__ == "__main__":
    print(fazer_login("admin' --", "qualquer"))
