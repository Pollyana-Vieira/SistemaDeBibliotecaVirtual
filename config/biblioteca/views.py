from django.shortcuts import render
from .forms import LivroForm


# Create your views here.

def listar_livros(request):
    #É uma consulta ao banco de dados, ela solicita ao Django todos os registros cadastrados da tabela livros
   livros = Livro.objects.all()

   # Envia os dados encontrados para um template HTML que é chamado listar_livros.html
   return render(request, "biblioteca/listar_livros.html", {"livros": livros})

def processa_formulario(request):
    return HttpResponse(TESTE)    

def cadastrar_livros(request):
    form = FormularioDeCadastro()

    return render(request, "biblioteca/cadastrar_livros.html", {'form': form})