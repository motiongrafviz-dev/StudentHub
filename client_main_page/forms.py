from django import forms
from .models import Advertisement,Category


class LoginInputs(forms.Form):
    username = forms.CharField(max_length=100, label="Имя", required=True)
    password = forms.CharField(max_length=100, label="пароль", required=True)
    email = forms.CharField(max_length=100, label="почта", required=True)





class AdvertisementForm(forms.ModelForm):
    class Meta:
        model = Advertisement

        fields = [
            "name",
            'slug',
            "description",
            "category",
            "price",
            "city",
            "image",
            "contac_information",
            "status",
        ]