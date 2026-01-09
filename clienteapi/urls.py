from django.urls import path
from . import views

urlpatterns = [
    #path('', views.home, name='home'),
    path('clientes/', views.fabricante_lista_api, name='fabricante_lista_api'),
    path('pedidos/', views.customer_list_api, name='customer_list_api'),
]