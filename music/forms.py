from django import forms
from .models import Track

class TrackUploadForm(forms.ModelForm):
    class Meta:
        model = Track
        fields = ['title', 'artist', 'audio_file', 'cover']

class SearchForm(forms.Form):
    q = forms.CharField(required=False, label='Поиск')
