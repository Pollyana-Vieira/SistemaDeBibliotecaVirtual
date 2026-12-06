from django.db import models

# Create your models here.
#Criação da classe gênero
class Genero(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
     return self.nome

class Livros(models.Model):
    titulo = models.Charfield(max_length=100)
    #'protect' se algum gênero for excluído impede a exclusão dos registros relacionados a ele
    genero = models.Foreingkey(Genero, on_delete=models.protect)
    autor = models.Charfield(max_length=100)
    paginas = models.Interfield(max_length=100)
    lendo =  models.Boolean(default=false)
    concluido = models.Boolean(default=false)
    ler = models.Charfield(max_length=100)

    def __str__(self):
     return self.titulo

    def __str__(self):
     return self.genero

    def __str__(self):
     return self.autor

    def __str__(self):
     return self.paginas

    def __str__(self):
     self.lendo = True
        self.save()

    def __str__(self):
     self.concluido = True
        self.save()

    def __str__(self):
     return self.ler


