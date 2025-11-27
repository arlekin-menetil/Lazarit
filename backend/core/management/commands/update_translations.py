import os
import subprocess
from django.core.management.base import BaseCommand
from django.conf import settings


from django.utils.translation import gettext_lazy as _
class Command(BaseCommand):
    help = _('Автоматически обновляет все переводы (makemessages + compilemessages)')

    def handle(self, *args, **options):
        locale_path = settings.BASE_DIR / "locale"

        self.stdout.write(self.style.MIGRATE_HEADING("🔁 Обновление переводов..."))

        if not locale_path.exists():
            os.makedirs(locale_path)
            self.stdout.write(f"📂 Создан каталог: {locale_path}")

        # Сканирование всех языков проекта
        languages = [lang[0] for lang in settings.LANGUAGES]

        for lang in languages:
            self.stdout.write(f"🌍 Генерация переводов для: {lang} ...")
            subprocess.run(
                ["python", "manage.py", "makemessages", "-l", lang, "--ignore", "venv", "--no-location"],
                cwd=settings.BASE_DIR,
            )

        # Компиляция в .mo
        self.stdout.write("⚙️ Компиляция переводов...")
        subprocess.run(["python", "manage.py", "compilemessages"], cwd=settings.BASE_DIR)

        self.stdout.write(self.style.SUCCESS("✅ Переводы успешно обновлены и скомпилированы!"))