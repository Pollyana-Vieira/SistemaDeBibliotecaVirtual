from django.db import models

# Create your models here.
#Armazena os gêneros literários
class Genero(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
     return self.nome

class Livro(models.Model):
    #Controle dos status de leitura
    STATUS_CHOICES = [
       ('quero_ler', 'Quero ler'),
       ('lendo', 'Lendo'),
       ('ja_li', 'Já li'),

    ]
    titulo = models.CharField(max_length=100)
    #'protect' se algum gênero for excluído impede a exclusão dos registros relacionados a ele
    #'foreignkey' relaciona o livro com o seu gênero
    genero = models.ForeignKey(Genero, on_delete=models.PROTECT)
    autor = models.CharField(max_length=100)
    paginas = models.IntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)

    def __str__(self):
     return self.titulo

    