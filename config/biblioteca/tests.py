from django.test import TestCase
from .models import Genero, Livro
from django.urls import reverse

# Create your tests here.

class GeneroModelTest(TestCase): #classe de teste para o modelo Genero

    def test_criar_genero(self): #define um teste
        genero = Genero.objects.create(nome="Romance") #'objects.create' cria e salva um genero no banco de dados

        self.assertEqual(genero.nome, "Romance") #verifica se o nome do genero criado é igual a "Romance"
        self.assertEqual(str(genero), "Romance") #'str' verifica se o nome do genero é igual a "Romance"
                                                 #quando o objeto é convertido para string


class LivroModelTest(TestCase):

    def test_criar_livro(self):
        genero = Genero.objects.create(nome="Fantasia")

        livro = Livro.objects.create(
            titulo="Caraval",
            genero=genero,
            autor="Stephanie Garber",
            paginas=286,
            status="quero_ler"
        )

        self.assertEqual(livro.titulo, "Caraval")
        self.assertEqual(str(livro), "Caraval")
        self.assertEqual(livro.genero, genero)

class ListarLivrosViewTest(TestCase): #teste de uma views

    def test_pagina_lista_livros(self):
        response = self.client.get(reverse('listar_livros'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'biblioteca/listar_livros.html')
        
class DataInicioModelTest(TestCase):

    def test_data_inicio_automatica(self):
        genero = Genero.objects.create(nome="Romance")

        livro = Livro.objects.create(
            titulo="A hipótese do amor",
            genero=genero,
            autor="Ali Hazelwood",
            paginas=336,
            status="lendo"
        )

        self.assertIsNotNone(livro.data_inicio)

class DataTerminoModelTest(TestCase):        

    def test_data_termino_automatica(self):
        genero = Genero.objects.create(nome="Fantasia")

        livro = Livro.objects.create(
            titulo="O príncipe cruel",
            genero=genero,
            autor="Holly Black",
            paginas=322,
            status="ja_li"
        )

        self.assertIsNotNone(livro.data_termino)
