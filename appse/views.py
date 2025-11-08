from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def index(request):
    return HttpResponse("Bienvenidos al sistema escolar")

def acercade(request):
    return render(request, "appse/acercade.html")
