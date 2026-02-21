from django import forms
from django.contrib.auth.models import User
from .models import Profile
from django.contrib.auth.forms import AuthenticationForm

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, label='Password')
    confirm = forms.CharField(widget=forms.PasswordInput, label='Confirm password')

    class Meta:
        model = User
        fields = ('username','email','first_name','last_name')

    def clean(self):
        cleaned = super().clean()
        p = cleaned.get('password')
        c = cleaned.get('confirm')
        if p != c:
            raise forms.ValidationError("Passwords do not match.")
        return cleaned

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ('phone','resume','job_status')

class LoginForm(AuthenticationForm):
    username = forms.CharField(label='Email or Username')