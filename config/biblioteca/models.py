from django.db import models

# Create your models here.
#Criação da classe gênero
class Genero(models.Model):
    name = models.Charfield(max_length=100)

    def __str__(self):
     return self.nome
     