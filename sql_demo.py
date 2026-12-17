import sqlite3

def setup_db():
    conn = sqlite3.connect(":memory:")  
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE users (name TEXT)")
    cursor.execute("INSERT INTO users (name) VALUES ('Алексей')")
    cursor.execute("INSERT INTO users (name) VALUES ('Мария')")
    conn.commit()
    return conn

def unsafe_search(conn, username):
    cursor = conn.cursor()
  
    query = "SELECT name FROM users WHERE name = '" + username + "'"
    print(f"SQL (небезопасный): {query}")
    try:
        cursor.execute(query)
        return cursor.fetchall()
    except Exception as e:
        return f"Ошибка SQL: {e}"

def safe_search(conn, username):
    cursor = conn.cursor()
    
    cursor.execute("SELECT name FROM users WHERE name = ?", (username,))
    return cursor.fetchall()

def main():
    conn = setup_db()

    print("=== Безопасный поиск ===")
    print("Ищем 'Алексей':", safe_search(conn, "Алексей"))
    print("Ищем 'Пётр' (нет в базе):", safe_search(conn, "Пётр"))
    print("Ищем с кавычкой: \"Алексей' OR '1'='1\":", safe_search(conn, "Алексей' OR '1'='1"))

    print("\n=== Небезопасный поиск (демонстрация) ===")
    print("Ищем 'Алексей':", unsafe_search(conn, "Алексей"))
    print("Ищем с кавычкой: \"Алексей' OR '1'='1\":", unsafe_search(conn, "Алексей' OR '1'='1"))

    conn.close()

if __name__ == "__main__":
    main()