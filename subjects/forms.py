from django import forms
from .models import Subject


class SubjectForm(forms.ModelForm):

    class Meta:

        model = Subject

        fields = [
            'name',
            'reference_id',
            'email',
            'subject_type'
        ]