from django import forms
from django.contrib.auth.models import User
from .models import Profile, Project
# PROJECT UPDATE FORM
class ProjectUpdateForm(forms.ModelForm):
    class Meta:
        model = Project
        exclude = ['creator']


# USER REGISTRATION FORM

class RegisterForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput
    )

    role = forms.ChoiceField(
        choices=Profile.ROLE_CHOICES
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password']
