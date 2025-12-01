import polib

po = polib.pofile("locale/ru/LC_MESSAGES/django.po")
po.save_as_mofile("locale/ru/LC_MESSAGES/django.mo")

po = polib.pofile("locale/uz/LC_MESSAGES/django.po")
po.save_as_mofile("locale/uz/LC_MESSAGES/django.mo")

po = polib.pofile("locale/en/LC_MESSAGES/django.po")
po.save_as_mofile("locale/en/LC_MESSAGES/django.mo")
