from django import forms
from .models import Organization
from django.contrib.auth.models import User


class OrganizationRegisterForm(forms.ModelForm):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Organization
        fields = [
            'organization_name',
            'organization_type',
            'email',
            'phone',
            'address',
            'website',
        ]