from django import forms
from .models import Category, ActiveSubstance


SORT_CHOICES = (
    ("relevance", "По релевантности"),
    ("price_asc", "Цена ↑"),
    ("price_desc", "Цена ↓"),
    ("name", "Название"),
)

RX_CHOICES = (
    ("", "Все"),
    ("yes", "Да"),
    ("no", "Нет"),
)


class SearchForm(forms.Form):
    q = forms.CharField(
        label="Поиск",
        required=False,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Введите название лекарства..."
        })
    )
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        required=False,
        empty_label="Все категории",
        widget=forms.Select(attrs={"class": "form-select"})
    )
    substance = forms.ModelChoiceField(
        queryset=ActiveSubstance.objects.all(),
        required=False,
        empty_label="Все действующие вещества",
        widget=forms.Select(attrs={"class": "form-select"})
    )
    city = forms.CharField(
        required=False,
        label="Город",
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Введите город"
        })
    )
    rx = forms.ChoiceField(
        choices=RX_CHOICES,
        required=False,
        label="Требуется рецепт",
        widget=forms.Select(attrs={"class": "form-select"})
    )
    price_min = forms.DecimalField(
        required=False,
        min_value=0,
        label="Цена от",
        widget=forms.NumberInput(attrs={
            "class": "form-control",
            "placeholder": "0"
        })
    )
    price_max = forms.DecimalField(
        required=False,
        min_value=0,
        label="Цена до",
        widget=forms.NumberInput(attrs={
            "class": "form-control",
            "placeholder": "10000"
        })
    )
    sort = forms.ChoiceField(
        choices=SORT_CHOICES,
        required=False,
        initial="relevance",
        label="Сортировка",
        widget=forms.Select(attrs={"class": "form-select"})
    )
