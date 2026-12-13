from django.urls import path
from . import views

urlpatterns = [
   path('', views.listar_livros, name='listar_livros'),
   path('cadastrar/', views.cadastrar_livros, name='cadastrar_livros'),
   path('editar/<int:id>/', views.editar_livro, name='editar_livro'),
   path('excluir/<int:id>/', views.excluir_livro, name='excluir_livro'),  
   path('generos/', views.listar_generos, name='listar_generos'),
   path('generos/cadastrar/', views.cadastrar_genero, name='cadastrar_genero'),
   path('generos/editar/<int:id>/', views.editar_genero, name='editar_genero'),
   path('generos/excluir/<int:id>/', views.excluir_genero, name='excluir_genero'),

]
