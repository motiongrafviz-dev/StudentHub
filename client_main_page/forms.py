from django import forms
from .models import Advertisement,Category


class LoginInputs(forms.Form):
    username = forms.CharField(max_length=100, label="Имя", required=True)
    password = forms.CharField(max_length=100, label="пароль", required=True)
    email = forms.CharField(max_length=100, label="почта", required=True)








class AdvertisementForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        required=False,
        label='Название объявления',
        widget=forms.TextInput(attrs={
            'placeholder': 'Например: Учебник по матанализу, 2 издание',
        })
    )

    description = forms.CharField(
        max_length=400,
        required=False,
        label='Описание',
        widget=forms.Textarea(attrs={
            'rows': 5,
            'placeholder': 'Опишите, что вы продаёте или предлагаете...',
        })
    )
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        required=False,
        label='Категория',
        empty_label='Выберите категорию',
    )

    price = forms.DecimalField(
        max_digits=5,
        decimal_places=2,
        required=False,
        label='Цена, ₽',
        widget=forms.NumberInput(attrs={
            'step': '0.01',
            'placeholder': '0.00',
        })
    )

    city = forms.CharField(
        max_length=60,
        required=False,
        label='Город',
        widget=forms.TextInput(attrs={
            'placeholder': 'Например: Москва',
        })
    )

    image = forms.CharField(
        max_length=1000,
        required=False,
        label='Ссылка на изображение',
        widget=forms.TextInput(attrs={
            'placeholder': 'https://example.com/photo.jpg',
        })
    )

    contac_information = forms.IntegerField(
        required=False,
        label='Контактный телефон',
        help_text='Внимание: модель хранит номер как SmallIntegerField (максимум 32767) — '
                   'реальный номер телефона туда не влезет, поле нужно менять на CharField.',
        widget=forms.NumberInput(attrs={
            'placeholder': 'Только цифры',
        })
    )
    status = forms.CharField(
        label="Статус",
        widget=forms.TextInput(attrs={
            "placeholder": "True или False"
        })
    )

