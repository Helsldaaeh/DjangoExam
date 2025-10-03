from django import forms
from .models import Note

class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['title', 'text']
        labels = {
            'title': 'Заголовок',
            'text': 'Текст'
        }
        widgets = {
            'text': forms.Textarea(attrs={'maxlength': 512}),
        }