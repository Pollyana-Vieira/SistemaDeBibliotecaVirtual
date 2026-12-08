from django.shortcuts import render
from .models import Genero, Livro

# Create your views here.
from .models Genero, Livro

def listar_livros(request):
    #É uma consulta ao banco de dados, ela solicita ao Django todos os registros cadastrados da tabela livros
livros = Livro.objects.all()

# Envia os dados encontrados para um template HTML que é chamado listar_livros.html
return render(request, "listar_livros.html", {"livros": livros})


