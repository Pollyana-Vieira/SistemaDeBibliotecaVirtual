from django import forms

class FormulárioDeCadastro(forms.Form):
    nome = forms.CharField(max_length=100)
    autor = forms.CharField(max_length=50)
    genero = forms.CharField(max_length=50)
    paginas = forms.IntegerField()
    status = forms.CharField(max_length=20, choices = STATUS_CHOICES)

    