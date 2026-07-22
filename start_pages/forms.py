from django import forms


class LoginInputs(forms.Form):
    username = forms.CharField(max_length=100, label="Имя", required=True)
    password = forms.CharField(max_length=100, label="пароль", required=True)
    email = forms.CharField(max_length=100, label="почта", required=True)




class Searched_posts(forms.Form):
    the_post = forms.CharField(max_length=100, label="Поиск объявлений", required=False)


class CommentsFrom(forms.Form):
    the_text_of_comment = forms.CharField(
    widget=forms.Textarea(attrs={
    "rows": 5,
    "cols": 40,
    "placeholder": "Введите описание...",}),
    max_length=100,
    )





