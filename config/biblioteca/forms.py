from django import forms
from .models import Livro

class LivroForm(forms.ModelForm): #'ModelForm' cria um formulária baseado em um model existente
    class Meta: #classe interna da classe de models
        model = Livro #Está informando qual model existente será utilizado
        fields = ('titulo', 'autor', 'genero', 'paginas', 'status') #Está definindo os campos que 
                                                                    #aparecerão no formulário
    

    