from django.shortcuts import render

def inicio(request):
    equipos = [
        'Real Madrid',
        'Liverpool',
        'Manchester United',
    ]
    return render(request, 'inicio.html', {'equipos': equipos})

def realmadrid(request):
    return render(request, 'realmadrid.html')

def liverpool(request):
    return render(request, 'liverpool.html')

def manchester(request):
    return render(request, 'manchester.html')