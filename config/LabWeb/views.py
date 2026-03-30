from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import Group
from django.contrib import messages


from .models import Cliente, Empleado, Area, Examen, Solicitud, DetalleSolicitud
from .forms import ClienteRegistroForm, ClienteActualizarForm, EmpleadoRegistroForm, AreaForm, ExamenForm


def es_admin(user):
    return user.groups.filter(name="administrador").exists()



#---------Vistas Publicas---------#


def inicio_publico(request):
    return render(request, "no_registrados/inicio.html")


def quienes_somos(request):
    return render(request, "no_registrados/quienes_somos.html")


def servicios(request):
    return render(request, "no_registrados/servicios.html")


def contacto(request):
    if request.method == "POST":
        nombre = request.POST["nombre"]
        email = request.POST["email"]
        telefono = request.POST["telefono"]
        mensaje = request.POST["mensaje"]
        print(nombre, email, telefono, mensaje)
    return render(request, "no_registrados/contacto.html")

#---------Autenticacion---------#

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            if user.groups.filter(name="administrador").exists():
                return redirect("listar_empleados")
            else:
                return redirect("inicio_registrados")
        
        return render(request, "auth/login.html")
    
    return render(request, "auth/login.html")


def logout_view(request):
    logout(request)
    return redirect("inicio_publico")

#---------Registro Cliente---------#

def registro_cliente(request):
    form = ClienteRegistroForm(request.POST or None)

    if form.is_valid():
        user = form.save()
        grupo = Group.objects.get(name="cliente")
        user.groups.add(grupo)
        return redirect("login")
    
    return render(request, "no_registrados/registro_cliente.html", {"form": form})
        

#---------Vistas Usuarios Registrados---------#

# DATOS CLIENTE
@login_required
def inicio_registrados(request):
    return render(request, "registrados/inicio.html")


@login_required
def mis_datos(request):
    cliente = request.user

    return render(request, "registrados/mis_datos.html", {"cliente": cliente})


@login_required
def editar_datos(request):
    cliente = request.user

    if request.method == "POST":
        form = ClienteActualizarForm(request.POST, instance=cliente)

        if form.is_valid():
            form.save()
            return redirect("mis_datos")
        
    else:
        form = ClienteActualizarForm(instance=cliente)
    
    contexto = {
        "form": form
    }

    return render(request, "registrados/editar_datos.html", contexto)

# EXAMENES

@login_required
def listar_examenes(request):
    examenes = Examen.objects.all()
    return render(request, "registrados/examenes.html", {"examenes": examenes})

def agregar_carrito(request, examen_id):
    carrito = request.session.get("carrito", [])

    if examen_id not in carrito:
        carrito.append(examen_id)
        messages.success(request, "Examen agregado al carrito.")
    else:
        messages.warning(request, "Este examen ya está en el carrito.")
    
    request.session["carrito"] = carrito
    return redirect("listar_examenes")


@login_required
def ver_carrito(request):
    carrito = request.session.get("carrito", [])
    examenes = Examen.objects.filter(id__in=carrito)

    total = sum(examen.precio for examen in examenes)

    return render(request, "registrados/carrito.html", {
        "examenes": examenes,
        "total": total    
        })

@login_required
def eliminar_del_carrito(request, examen_id):
    carrito = request.session.get("carrito", [])

    if examen_id in carrito:
        carrito.remove(examen_id)

    request.session["carrito"] = carrito

    return redirect("ver_carrito")

@login_required
def confirmar_solicitud(request):
    carrito = request.session.get("carrito", [])
    nombre_solicitante_form = request.POST.get("nombre_solicitante")
    rut_solicitante_form = request.POST.get("rut_solicitante")

    if not carrito:
        return redirect("listar_examenes")

    solicitud = Solicitud.objects.create(
        cliente=request.user,
        nombre_solicitante=nombre_solicitante_form,
        rut_solicitante=rut_solicitante_form,
        total=0
    )

    examenes = Examen.objects.filter(id__in=carrito)

    total = 0

    for examen in examenes:
        DetalleSolicitud.objects.create(
            solicitud=solicitud,
            examen=examen
        )
        total += examen.precio

    solicitud.total = total
    solicitud.save()

    request.session["carrito"] = []

    return redirect("mis_solicitudes")

@login_required
def mis_solicitudes(request):
    solicitudes = Solicitud.objects.filter(cliente=request.user)
    return render(request, "registrados/mis_solicitudes.html", {"solicitudes": solicitudes})

@login_required
def detalle_solicitud(request, solicitud_id):
    solicitud = get_object_or_404(Solicitud, id=solicitud_id, cliente=request.user)
    detalles = DetalleSolicitud.objects.filter(solicitud=solicitud)
    return render(request, "registrados/detalle_solicitud.html", {"solicitud": solicitud, "detalles": detalles})

#---------Vistas Administradores---------#

# EMPLEADOS

@login_required
@user_passes_test(es_admin)
def listar_empleados(request):
    empleados = Empleado.objects.all()
    return render(request, "admin/empleados/listar.html", {"empleados": empleados})


@login_required
@user_passes_test(es_admin)
def crear_empleado(request):
    form = EmpleadoRegistroForm(request.POST or None, request.FILES or None)

    if form.is_valid():
        form.save()
        return redirect("listar_empleados")
    
    return render(request, "admin/empleados/form.html", {"form": form})


@login_required
@user_passes_test(es_admin)
def editar_empleado(request, empleado_id):
    empleado = get_object_or_404(Empleado, id=empleado_id)
    form = EmpleadoRegistroForm(request.POST or None, request.FILES or None, instance=empleado)
    
    if form.is_valid():
        form.save()
        return redirect("listar_empleados")
    
    return render(request, "admin/empleados/form.html", {"form": form})


@login_required
@user_passes_test(es_admin)
def eliminar_empleado(request, empleado_id):
    empleado = get_object_or_404(Empleado, id=empleado_id)
    texto_confirmacion = "¿Estás seguro de que deseas eliminar este empleado?"
    if request.method == "POST":
        empleado.delete()
        return redirect("listar_empleados")
    return render(
        request, 
        "admin/empleados/form.html", 
        {"empleado": empleado, "texto_confirmacion": texto_confirmacion}
    )

# AREAS

@login_required
@user_passes_test(es_admin)
def listar_areas(request):
    areas = Area.objects.all()
    return render(request, "admin/areas/listar.html", {"areas": areas})


@login_required
@user_passes_test(es_admin)
def crear_area(request):
    form = AreaForm(request.POST or None, request.FILES or None)

    if form.is_valid():
        form.save()
        return redirect("listar_areas")
    
    return render(request, "admin/areas/form.html", {"form": form})


@login_required
@user_passes_test(es_admin)
def editar_area(request, area_id):
    area = get_object_or_404(Area, id=area_id)
    form = AreaForm(request.POST or None, request.FILES or None, instance=area)
    
    if form.is_valid():
        form.save()
        return redirect("listar_areas")
    
    return render(request, "admin/areas/form.html", {"form": form})


@login_required
@user_passes_test(es_admin)
def eliminar_area(request, area_id):
    area = get_object_or_404(Area, id=area_id)
    texto_confirmacion = "¿Estás seguro de que deseas eliminar esta area?" 
    
    if request.method == "POST":
        area.delete()
        return redirect("listar_areas")
    
    return render(
        request, 
        "admin/areas/form.html", 
        {"area": area, "texto_confirmacion": texto_confirmacion}
    )

# EXAMENES
@login_required
@user_passes_test(es_admin)
def listar_examenes_admin(request):
    examenes = Examen.objects.all()
    return render(request, "admin/examenes/listar.html", {"examenes": examenes})

@login_required
@user_passes_test(es_admin)
def crear_examen(request):
    form = ExamenForm(request.POST or None, request.FILES or None)

    if form.is_valid():
        form.save()
        return redirect("listar_examenes_admin")
    
    return render(request, "admin/examenes/form.html", {"form": form})


@login_required
@user_passes_test(es_admin)
def editar_examen(request, examen_id):
    examen = get_object_or_404(Examen, id=examen_id)
    form = ExamenForm(request.POST or None, instance=examen)

    if form.is_valid():
        form.save()
        return redirect("listar_examenes_admin")
    
    return render(request, "admin/examenes/form.html", {"form": form})


@login_required
@user_passes_test(es_admin)
def eliminar_examen(request, examen_id):
    examen = get_object_or_404(Examen, id=examen_id)
    texto_confirmacion = "¿Estás seguro de que deseas eliminar este examen?"
    
    if request.method == "POST":
        examen.delete()
        return redirect("listar_examenes_admin")
    
    return render(
        request, 
        "admin/examenes/form.html", 
        {"examen": examen, "texto_confirmacion": texto_confirmacion}
    )

# CLIENTE

@login_required
@user_passes_test(es_admin)
def listar_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, "admin/clientes/listar.html", {"clientes": clientes})

@login_required
@user_passes_test(es_admin)
def editar_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)
    form = ClienteRegistroForm(request.POST or None, instance=cliente)

    if form.is_valid():
        form.save()
        return redirect("listar_clientes")
    
    return render(request, "admin/clientes/form.html", {"form": form})

@login_required
@user_passes_test(es_admin)
def eliminar_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)
    texto_confirmacion = "¿Estás seguro de que deseas eliminar este cliente?"
    
    if request.method == "POST":
        cliente.delete()
        return redirect("listar_clientes")
    
    return render(
        request, 
        "admin/clientes/form.html", 
        {"cliente": cliente, "texto_confirmacion": texto_confirmacion}
    )






    








    




















