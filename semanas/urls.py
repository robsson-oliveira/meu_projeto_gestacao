from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_semanas, name='lista_semanas'),
    path('<int:semana>/', views.detalhe_semana, name='detalhe_semana'),
]