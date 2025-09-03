from django.urls import path
from . import views  # Importa as views do próprio app

urlpatterns = [
    path('', views.blog, name='blog'),  # Rota principal do blog
    path('info/', views.info, name='blog-info'),  # Rota de informações
]