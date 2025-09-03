from django.shortcuts import render
from django.http import HttpResponse

def blog(request):
    return render(request, 'blog/home.html')

def info(request):
    return render(request, 'blog/info.html')