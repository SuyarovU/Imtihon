from django import forms
from .models import Movie


class CreateForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['title', 'director', 'genre', 'release_date', 'rating', 'description']
