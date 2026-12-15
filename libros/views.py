from django.shortcuts import render

def home(request):
    # Muestra la pagina principal
    return render(request, 'libros/home.html')
