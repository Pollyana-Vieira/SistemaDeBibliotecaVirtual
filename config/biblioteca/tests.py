from django.test import TestCase
from .models import Genero

# Create your tests here.

class GeneroModelTest(TestCase): #classe de teste para o modelo Genero

    def test_criar_genero(self): #define um teste
        genero = Genero.objects.create(nome="Romance") #'objects.create' cria e salva um genero no banco de dados

        self.assertEqual(genero.nome, "Romance") #verifica se o nome do genero criado é igual a "Romance"
        self.assertEqual(str(genero), "Romance") #'str' verifica se o nome do genero é igual a "Romance"
                                                 #quando o objeto é convertido para string
                                                 