from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.core.validators import MinLengthValidator, RegexValidator

from .models import User


class SignUpForm(UserCreationForm):
    username = forms.CharField(
        max_length=20,
        min_length=3,
        validators=[
            MinLengthValidator(3),
            RegexValidator(r'^[A-Za-z0-9_]+$', 'Use letters, digits and underscores only.'),
        ],
        widget=forms.TextInput(attrs={
            'autocomplete': 'username',
            'pattern': '[A-Za-z0-9_]+',
            'title': 'Use letters, digits and underscores only.',
        }),
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'autocomplete': 'email'}),
    )
    role = forms.ChoiceField(
        choices=User.Role.choices,
        widget=forms.Select(attrs={'required': True}),
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email', 'role')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({
            'autocomplete': 'new-password',
            'minlength': 8,
            'pattern': r'(?=.*[a-z])(?=.*[A-Z])(?=.*[0-9]).{8,}',
            'title': 'Use at least 8 characters, including an uppercase letter, a lowercase letter and a digit.',
        })
        self.fields['password2'].widget.attrs.update({
            'autocomplete': 'new-password',
        })

    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError('That username is already in use.')
        return username

    def clean_email(self):
        email = self.cleaned_data['email']
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('An account with this email already exists.')
        return email


class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={
        'autocomplete': 'username',
        'required': True,
    }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'autocomplete': 'current-password',
        'required': True,
    }))

    error_messages = {
        'invalid_login': 'Invalid username or password.',
        'inactive': 'Invalid username or password.',
    }
