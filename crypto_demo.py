import base64
import hashlib

# ===== Эксперимент А. Base64 =====
print("=== Эксперимент А: Base64 ===")
original = "Учебный проект"
encoded = base64.b64encode(original.encode('utf-8')).decode('utf-8')
decoded = base64.b64decode(encoded).decode('utf-8')
print(f"Исходная строка: {original}")
print(f"Base64: {encoded}")
print(f"Восстановленная: {decoded}")
print(f"Совпадает: {original == decoded}\n")

# ===== Эксперимент Б. SHA-256 =====
print("=== Эксперимент Б: SHA-256 ===")
text1 = "Учебный текст для проверки целостности."
text2 = "Учебный текст для проверки целостности!"  # изменён один символ (точка -> восклицательный знак)

hash1 = hashlib.sha256(text1.encode('utf-8')).hexdigest()
hash2 = hashlib.sha256(text2.encode('utf-8')).hexdigest()

print(f"Текст 1: {text1}")
print(f"SHA-256 (1): {hash1}")
print(f"Текст 2: {text2}")
print(f"SHA-256 (2): {hash2}")
print(f"Хеши совпадают: {hash1 == hash2}\n")

# ===== Эксперимент В. Выбор способа защиты =====
print("=== Эксперимент В: Выбор способа защиты ===")
print("1. Передача секретного сообщения -> Шифрование (например, AES) + защищённый канал (HTTPS).")
print("2. Проверка целостности файла -> Хеширование (SHA-256).")
print("3. Хранение пароля -> Хеширование с солью (bcrypt, Argon2, scrypt).")