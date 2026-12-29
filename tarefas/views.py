from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def lista_tarefas(request):
    return HttpResponse("Minha primeira lista de tarefas!")
