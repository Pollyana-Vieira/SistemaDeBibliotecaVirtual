from django.db import models

# Create your models here.
#Criação da classe gênero
class Genero(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
     return self.nome

class Livros(models.Model):

    STATUS_CHOICES = [
       ('quero_ler', 'Quero ler'),
       ('lendo', 'Lendo'),
       ('ja_li', 'Já li'),

    ]
    titulo = models.Charfield(max_length=100)
    #'protect' se algum gênero for excluído impede a exclusão dos registros relacionados a ele
    genero = models.ForeignKey(Genero, on_delete=models.PROTECT)
    autor = models.Charfield(max_length=100)
    paginas = models.Integerfield()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)

    def __str__(self):
     return self.titulo

    