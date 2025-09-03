from django.shortcuts import render

def index(request):
    context = {
        'titulo': 'Meu Site Django',
        'usuario': 'marll'
    }
    return render(request, 'home/home.html', context)