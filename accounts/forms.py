import re
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


class RegistrationForm(UserCreationForm):
    first_name = forms.CharField(label="نام",
                                 max_length=150,
                                 )

    last_name = forms.CharField(label="نام خانوادگی",
                                max_length=150
                                )
    
    email = forms.EmailField(label='ایمیل',
                             required=False,
                             )

    username = forms.CharField(label="شماره موبایل",max_length=11)

    password1 = forms.CharField(
        label= "رمز عبور ",
        widget=forms.PasswordInput
    )

    password2 = forms.CharField(
        label= "تکرار رمز عبور  ",
        widget=forms.PasswordInput
    )

    class Meta:
        model = User
        fields = ('username',
                  'first_name',
                  'last_name',
                  'email',
                  )
    def clean_username(self):
        username = self.cleaned_data['username']

        # Transform the Persion numbers into English numbers
        digits = str.maketrans(
            '۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩',
            '01234567890123456789'
        )

        username = username.translate(digits)
        username = username.replace(' ','').replace('-','')

        # cheking iranian phone number structure
        if not re.fullmatch(r'09\d{9}',username):
            raise ValidationError(
               " شماره موبایل معتبر نیست "
            )
        return username

    
    
