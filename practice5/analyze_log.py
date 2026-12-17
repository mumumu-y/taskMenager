import os

def analyze_log(file_path):
    # Проверка на существование файла (обработка ошибки)
    if not os.path.exists(file_path):
        print(f"Ошибка: файл {file_path} не найден.")
        return

    counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            for level in counts:
                if line.startswith(level):
                    counts[level] += 1
                    
    print("Сводка по журналу:")
    for level, count in counts.items():
        print(f"{level}: {count}")

if __name__ == "__main__":
    # Штатный запуск (укажите правильный путь к файлу)
    print("--- Штатный запуск ---")
    analyze_log("practice5/log.txt") 
    
    # Ошибочный запуск (проверка на несуществующий файл)
    print("\n--- Ошибочный запуск ---")
    analyze_log("practice5/missing.txt")