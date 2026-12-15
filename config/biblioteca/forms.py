from django import forms
from .models import Livro, Genero

class LivroForm(forms.ModelForm):
    """cria um formulário baseado no model Livro"""
    class Meta: #classe interna da classe de models
        model = Livro #Está informando qual model existente será utilizado
        fields = ('titulo', 'autor', 'genero', 'paginas', 'status') #Está definindo os campos que 
                                                                    #aparecerão no formulário
    
class GeneroForm(forms.ModelForm):
    """cria um formulário baseado no model Genero"""
    class Meta:
        model = Genero
        fields = ('nome',)
    