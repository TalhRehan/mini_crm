from django import forms
from .models import Lead, Note


class LeadForm(forms.ModelForm):

    class Meta:
        model = Lead
        fields = ['full_name', 'email', 'phone', 'source', 'status', 'remarks', 'assigned_to']
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'e.g. John Smith'}),
            'email':     forms.EmailInput(attrs={'placeholder': 'e.g. john@company.com'}),
            'phone':     forms.TextInput(attrs={'placeholder': 'e.g. 0300-1234567'}),
            'source':    forms.TextInput(attrs={'placeholder': 'e.g. Facebook, Referral, Website'}),
            'remarks':   forms.Textarea(attrs={'rows': 3, 'placeholder': 'Any additional notes about this lead...'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            existing = field.widget.attrs.get('class', '')
            field.widget.attrs['class'] = (existing + ' form-control').strip()
        self.fields['status'].widget.attrs['class'] = 'form-select'
        self.fields['assigned_to'].widget.attrs['class'] = 'form-select'
        self.fields['assigned_to'].required = False
        self.fields['email'].required = False
        self.fields['phone'].required = False
        self.fields['source'].required = False
        self.fields['remarks'].required = False


class NoteForm(forms.ModelForm):

    class Meta:
        model = Note
        fields = ['body']
        widgets = {
            'body': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'e.g. Called client, sent quotation, waiting for reply...',
                'class': 'form-control',
            })
        }
        labels = {'body': 'Add a Note'}