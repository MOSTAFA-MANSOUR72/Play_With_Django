from django import forms

from .models import Donation, Project


class DonationForm(forms.ModelForm):
    class Meta:
        model = Donation
        fields = ('amount', 'anonymous')
        widgets = {
            'amount': forms.NumberInput(attrs={'min': 1, 'step': 'any', 'placeholder': 'EGP 0.00'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['amount'].label = 'Donation Amount'
        self.fields['anonymous'].label = 'Donate anonymously'


class ProjectForm(forms.ModelForm):
    tags_input = forms.CharField(
        label='Tags',
        required=False,
        help_text='Comma-separated tag names',
    )

    class Meta:
        model = Project
        fields = ('title', 'details', 'target', 'start_date', 'end_date', 'category', 'tags_input', 'cover_image')
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
            'details': forms.Textarea(attrs={'rows': 5}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            existing_tags = ', '.join(self.instance.tags.values_list('name', flat=True))
            self.fields['tags_input'].initial = existing_tags
