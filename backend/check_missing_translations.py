import os
import subprocess

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
LANGUAGES = ["ru", "uz", "en"]

# Только твои основные приложения
ALLOWED_DIRS = [
    "core", "home", "users", "orders", "shop",
    "notifications", "marketing", "payme_integration",
    "chat", "lazarit"
]


def clean_file(path: str):
    """Добавляет импорт gettext_lazy после __future__, если нужно"""
    if (
        "venv" in path
        or "site-packages" in path
        or "__pycache__" in path
        or not any(d in path for d in ALLOWED_DIRS)
    ):
        return False

    with open(path, "r", encoding="utf-8") as f:
        content = f.readlines()

    # Пропускаем, если уже есть импорт перевода
    if any("gettext_lazy" in line for line in content):
        return False

    new_lines = []
    inserted = False

    for line in content:
        new_lines.append(line)
        if line.startswith("from __future__ import") and not inserted:
            new_lines.append("from django.utils.translation import gettext_lazy as _\n")
            inserted = True

    if not inserted:
        # если не было future-импортов — вставляем в самое начало
        new_lines.insert(0, "from django.utils.translation import gettext_lazy as _\n")

    with open(path, "w", encoding="utf-8") as f:
        f.writelines(new_lines)

    print(f"✅ Исправлен файл: {path}")
    return True


def walk_project(root_dir):
    fixed_files = []
    for root, _, files in os.walk(root_dir):
        for file in files:
            if file.endswith(".py"):
                path = os.path.join(root, file)
                if clean_file(path):
                    fixed_files.append(path)
    return fixed_files


def update_translations():
    print("\n🌍 Проверка и обновление переводов")
    print("=" * 60)
    for lang in LANGUAGES:
        print(f"\n🗂 Обрабатываю язык: {lang}")
        try:
            # 🔥 добавлены игнор-флаги, чтобы пропускать venv и прочее
            subprocess.run(
                [
                    "python", "manage.py", "makemessages",
                    "-l", lang,
                    "--ignore", "venv/*",
                    "--ignore", "*/venv/*",
                    "--ignore", "*/node_modules/*",
                    "--ignore", "*/migrations/*",
                    "--ignore", "*/__pycache__/*",
                    "--ignore", "*/static/*",
                ],
                check=True,
            )
            subprocess.run(["python", "manage.py", "compilemessages"], check=True)
            print(f"✅ Переводы для языка {lang} обновлены")
        except subprocess.CalledProcessError:
            print(f"⚠ Ошибка при обработке языка {lang}")


if __name__ == "__main__":
    print("🛠 Запускаю безопасную проверку i18n импортов...\n")
    fixed_files = walk_project(PROJECT_ROOT)
    print(f"\n🔍 Исправлено файлов: {len(fixed_files)}")
    update_translations()
