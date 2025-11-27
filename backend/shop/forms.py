from django import forms

from django.utils.translation import gettext_lazy as _
class ProductImportForm(forms.Form):
    file = forms.FileField(label=_('Выберите Excel файл'))