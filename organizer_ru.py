import os
import shutil

# 1. Настройки (что и куда класть)
extensions = {
    "Изображения": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg", ".ico"],
    "Видео": [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".webm"],
    "Музыка": [".mp3", ".wav", ".flac", ".aac", ".m4a"],
    "Документы": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".odt", ".csv"],
    "Архивы": [".zip", ".rar", ".7z", ".tar", ".gz", ".iso"],
    "Установщики": [".exe", ".msi", ".bat", ".cmd", ".apk", ".msix"],
    "Код": [".py", ".html", ".css", ".js", ".json", ".xml", ".sql"],
    "Сертификаты": [".p7b", ".cer", ".crt", ".pem", ".key"],
    "Торренты": [".torrent"]
}

path = os.getcwd()
print(f"📂 Работаю в папке: {path}")

files = os.listdir(path)

for file in files:
    # Пропускаем сам скрипт
    if "cleaner" in file or "debug" in file:
        continue

    # Получаем расширение (все в нижний регистр)
    filename, extension = os.path.splitext(file)
    extension = extension.lower()

    # Если это папка (нет расширения), пропускаем
    if not extension:
        continue

    print(f"🔎 Проверяю файл: {file} (Расширение: {extension})")

    # Ищем папку назначения
    target_folder = "Others"  # По умолчанию - в "Разное"
    
    for folder, ext_list in extensions.items():
        if extension in ext_list:
            target_folder = folder
            break
    
    # Перемещаем
    try:
        # Создаем папку, если нет
        if not os.path.exists(target_folder):
            os.mkdir(target_folder)
            
        # Формируем пути
        src = os.path.join(path, file)
        dst = os.path.join(path, target_folder, file)
        
        # Двигаем
        shutil.move(src, dst)
        print(f"   ✅ Перемещен в -> {target_folder}")
        
    except Exception as e:
        print(f"   ❌ Ошибка: {e}")

print("\n✨ Готово! Нажми Enter.")
input()