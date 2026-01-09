from django.shortcuts import render
import requests
from django.core import serializers

# Create your views here.

def fabricante_lista_api(request):
    response = requests.get('http://127.0.0.1:8000/api/v1/manufacturers/')
    fabricantes = response.json()
    return render(request, 'clienteapi/fabricante_lista.html', {'fabricantes': fabricantes})

def customer_list_api(request):
    response = requests.get('http://127.0.0.1:8000/api/v1/orders_mejorado/')
    clientes = response.json()
    return render(request, 'clienteapi/customer_list.html', {'clientes': clientes})