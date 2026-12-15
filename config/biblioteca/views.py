from django.shortcuts import render, redirect,  get_object_or_404
from django.contrib import messages 
from django.db.models.deletion import ProtectedError

from .models import Livro, Genero
from .forms import LivroForm, GeneroForm

def listar_livros(request):
    """Exibe todos os livros cadastrados."""

    #É uma consulta ao banco de dados, ela solicita ao Django todos os registros cadastrados da tabela livros
    livros = Livro.objects.all()

   # Envia os dados encontrados para um template HTML que é chamado listar_livros.html
    return render(request, "biblioteca/listar_livros.html", {"livros": livros})


def cadastrar_livros(request):
        """Cadastra um novo livro."""

        if request.method == 'POST': #pega os dados do formulário
            form = LivroForm(request.POST) #pega esses dados e coloca dentro do formulário do django
        
            if form.is_valid(): #aqui verifica se os dados atende as regras de LivroForm
              form.save() #se os dados forem válidos, ele salva no banco de dados
              messages.success(request, "Livro cadastrado com sucesso!")

              return redirect('listar_livros')# vai levar para a página que tem a lista de livros 
        else:
            form = LivroForm()

        return render(request, "biblioteca/cadastrar_livro.html", {'form': form}) 


def editar_livro(request, id):
    """Edita os dados de um livro cadastrado."""

    livro = get_object_or_404(Livro, id=id)

    if request.method == 'POST':
         form = LivroForm(request.POST, instance=livro)

         if form.is_valid():
             form.save()
             messages.success(request, "Livro editado com sucesso!") #mensagem que vai aparecer quando o livro for editado
             return redirect('listar_livros')
    else:
        form = LivroForm(instance=livro)     

    return render(request, "biblioteca/editar_livro.html", {'form': form}) 


def excluir_livro(request, id):
    """Exclui um livro cadastrado."""
    livro = get_object_or_404(Livro, id=id)

    if request.method == 'POST':
        livro.delete()
        messages.success(request, "Livro excluído com sucesso!") 
        return redirect('listar_livros')

    return render(request, "biblioteca/excluir_livro.html", {'livro': livro})       

def listar_generos(request):
    """Exibe todos os gêneros cadastrados."""

    generos = Genero.objects.all()

    return render(request, "biblioteca/listar_generos.html", {"generos": generos})

def cadastrar_genero(request):
    """Cadastra um novo gênero."""

    if request.method == 'POST':
        form = GeneroForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Gênero cadastrado com sucesso!")
            return redirect('listar_generos')
    else:
        form = GeneroForm()

    return render(request, "biblioteca/cadastrar_genero.html", {'form': form})


def editar_genero(request, id):
    """Edita os dados de um gênero cadastrado."""

    genero = get_object_or_404(Genero, id=id)

    if request.method == 'POST':
        form = GeneroForm(request.POST, instance=genero)

        if form.is_valid():
            form.save()
            messages.success(request, "Gênero editado com sucesso!")
            return redirect('listar_generos')
    else:
        form = GeneroForm(instance=genero)

    return render(request, "biblioteca/editar_genero.html", {'form': form})


def excluir_genero(request, id):
    """Exclui um gênero cadastrado mas impede a exclusão se houver livros associados."""
    genero = get_object_or_404(Genero, id=id)

    if request.method == 'POST':
        try:
            genero.delete()
            messages.success(request, "Gênero excluído com sucesso!")

        except ProtectedError:
            messages.error(
                request,
                "Não é possível excluir este gênero, pois existem livros associados a ele."
            )

        return redirect('listar_generos')

    return render(request, "biblioteca/excluir_genero.html", {'genero': genero})