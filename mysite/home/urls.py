from django.urls import path
from . import views  # Importa as views do próprio app

urlpatterns = [
    path('', views.index, name='home'),  # Rota principal (página inicial)
]
