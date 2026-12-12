from django.urls import path
from . import views

urlpatterns = [
   path('', views.listar_livros, name='listar_livros'),
   path('processa_formulario/', views.processa_formulario, name='processa_formulario'),

]