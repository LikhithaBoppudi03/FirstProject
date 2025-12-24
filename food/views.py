from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def muttonbiryani(request):
    return HttpResponse('Having Muttonbiryani with coke')

def donnebiryani(request):
    return HttpResponse('<h1>Bangalore donne biryani</h1>')