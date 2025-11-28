from django.shortcuts import render
from django.http import HttpResponse

def lero(request):
    return render(request, 'index.html')
def hola(request):
    return render(request, "index1.html")
# Create your views here.
