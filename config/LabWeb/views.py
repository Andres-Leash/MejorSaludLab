from django.shortcuts import render

# Create your views here.


def inicio(request):
    return render(request, "inicio.html")


def quienes_somos(request):
    return render(request, "quienes_somos.html")


def servicios(request):
    return render(request, "servicios.html")


def contacto(request):
    if request.method == "POST":
        nombre = request.POST["nombre"]
        email = request.POST["email"]
        telefono = request.POST["telefono"]
        mensaje = request.POST["mensaje"]
        print(nombre, email, telefono, mensaje)
    return render(request, "contacto.html")
