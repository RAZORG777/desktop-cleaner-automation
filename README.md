# 📂 Python File Organizer & Cleaner

Мощный скрипт для автоматической сортировки файлов и очистки рабочего пространства. Идеален для поддержания порядка в папках "Загрузки" или "Рабочий стол".

## 🚀 Возможности
Скрипт анализирует расширения файлов и распределяет их по тематическим папкам.

* Мультиформатность: Поддерживает изображения, видео, документы, архивы, установщики и код.
* Администрирование: Специальная поддержка сертификатов безопасности (.cer, .p7b, .crt, .key).
* Безопасность: Неизвестные файлы не удаляются, а бережно перемещаются в папку Others.
* Чистота: Игнорирует системные файлы и сам скрипт, предотвращая ошибки.

## 🛠️ Технологии
Проект написан на чистом Python с использованием только стандартных библиотек.
* os — взаимодействие с файловой системой.
* shutil — высокоуровневые операции с файлами.

Зависимости не требуются! Работает "из коробки" на любой машине с Python.

## ⚙️ Настройка
Вы можете легко добавить свои типы файлов в словаре extensions внутри скрипта:

`python
extensions = {
    "Images": [".jpg", ".png", ...],
    "MyCustomFolder": [".myformat"] 
}

📦 Как запустить
 * Скачайте файл organizer.py и поместите его в папку, которую нужно разобрать.
 * Запустите через терминал:
   python organizer.py
## Дополнение
Чтобы файлы переместились в названные на русском языке папки - запустите organizer_ru.py, на английском - organizer_en.py   

 * Следуйте инструкциям на экране.
Автор: [RAZORG777]

📂 Python File Organizer & Cleaner
A powerful script designed to automatically sort files and clean up your workspace. Perfect for keeping your "Downloads" or "Desktop" folders organized.
🚀 Features
The script analyzes file extensions and categorizes them into thematic folders.
 * Multi-format Support: Supports images, videos, documents, archives, installers, and code.
 * System Administration: Special support for security certificates (.cer, .p7b, .crt, .key).
 * Safety: Unknown files are not deleted but carefully moved to an Others folder.
 * Cleanliness: Ignores system files and the script itself to prevent errors.
🛠 Technologies
The project is written in pure Python using only standard libraries.
 * os — interaction with the file system.
 * shutil — high-level file operations.
No dependencies required! Works "out of the box" on any machine with Python installed.
⚙️ Configuration
You can easily add your own file types to the extensions dictionary inside the script:
extensions = {
    "Images": [".jpg", ".png", ...],
    "MyCustomFolder": [".myformat"] 
}

📦 How to Run
 * Download the organizer.py file and place it in the folder you want to organize.
 * Run via terminal:
   python organizer.py

🌍 Language Options
 * To sort files into folders named in Russian, run: organizer_ru.py
 * To sort files into folders named in English, run: organizer_en.py
Follow the on-screen instructions.
Author: [RAZORG777]
