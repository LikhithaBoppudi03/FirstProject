from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def eyeliner(request):
    return HttpResponse('swiss beauty eyeliner')
def smartwatch(request):
    return HttpResponse('<i><h1>Apple smartwatch</h1></i>')
