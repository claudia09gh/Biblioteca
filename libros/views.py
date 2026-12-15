from django.shortcuts import render, get_object_or_404
from .models import Libro


def home(request):
    # Muestra la pagina principal
    return render(request, 'libros/home.html')


def lista_libros(request):
    # Obtiene todos los libros
    libros = Libro.objects.all()

    # Envia los libros al template
    return render(request, 'libros/lista_libros.html', {'libros': libros})

def detalle_libro(request, libro_id):
    # Busca el libro por su id
    libro = get_object_or_404(Libro, id=libro_id)
    print(libro.id, libro.titulo, libro.autor)

    # Envia el libro al template 
    return render(request, 'libros/detalle_libro.html', {'libro': libro})