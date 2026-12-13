from django.urls import path
from . import views

urlpatterns = [
   path('', views.listar_livros, name='listar_livros'),
   path('cadastrar/', views.cadastrar_livros, name='cadastrar_livros'),

]
