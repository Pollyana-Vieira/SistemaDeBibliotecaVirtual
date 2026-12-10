from django.db import models
from django.utils import timezone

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
       ('ja_li', 'Concluído'),

    ]
    titulo = models.CharField(max_length=100)
    #'protect' se algum gênero for excluído impede a exclusão dos registros relacionados a ele
    #'foreignkey' relaciona o livro com o seu gênero
    genero = models.ForeignKey(Genero, on_delete=models.PROTECT)
    autor = models.CharField(max_length=100)
    paginas = models.IntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    data_inicio = models.DateField(null=True, blank=True) #'blank' permite que o formulário deixe o campo sem preenchimento
    data_termino = models.DateField(null=True, blank=True)

    def save(self, *args, **kwargs):
        if self.status == 'lendo' and not self.data_inicio:   #'and' duas condições que tem que ser atendidas: 'lendo' e 'data_inicio'
            self.data_inicio = timezone.localdate()           #'not' é que se o campo de data estiver vazio (no python é igual a false) 
                                                              #o not inverte essa condição para verdadeiro.
    
        if self.status == 'ja_li' and not self.data_termino:
            self.data_termino = timezone.localdate()

            super().save(*args, **kwargs)       

    def __str__(self):
     return self.titulo

    