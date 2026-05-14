from django import forms
from ckeditor.widgets import CKEditorWidget
from .models import Page


class PageForm(forms.ModelForm):
    content = forms.CharField(widget=CKEditorWidget())

    class Meta:
        model = Page
        fields = ['title', 'subtitle', 'content', 'image']
        labels = {
            'title': 'Título',
            'subtitle': 'Subtítulo',
            'content': 'Contenido',
            'image': 'Imagen',
        }
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Título del artículo'}),
            'subtitle': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Subtítulo'}),
        }
