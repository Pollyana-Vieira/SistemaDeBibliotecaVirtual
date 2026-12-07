from django.contrib import admin
from .models import Genero, Livro

# Register your models here.
#Exibe o modelo Genero e Livro na tela do admin
admin.site.register(Genero)
admin.site.register(Livro)