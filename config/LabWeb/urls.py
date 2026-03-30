from django.urls import path
from . import views


urlpatterns = [
    # Publicas
    path("", views.inicio_publico, name="inicio_publico"),
    path("quienes_somos/", views.quienes_somos, name="quienes_somos"),
    path("servicios/", views.servicios, name="servicios"),
    path("contacto/", views.contacto, name="contacto"),
    # Autenticacion
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    # Registro Cliente
    path("registro_cliente/", views.registro_cliente, name="registro_cliente"),
    # Vistas Usuarios Registrados
    path("inicio_registrados/", views.inicio_registrados, name="inicio_registrados"),
    path("mis_datos/", views.mis_datos, name="mis_datos"),
    path("editar_datos/", views.editar_datos, name="editar_datos"),
    path("examenes/", views.listar_examenes, name="listar_examenes"),
    path("agregar_carrito/<int:examen_id>/", views.agregar_carrito, name="agregar_carrito"),
    path("ver_carrito/", views.ver_carrito, name="ver_carrito"),
    path("carrito/eliminar/<int:examen_id>/", views.eliminar_del_carrito, name="eliminar_del_carrito"),
    path("confirmar_solicitud/", views.confirmar_solicitud, name="confirmar_solicitud"),
    path("mis_solicitudes/", views.mis_solicitudes, name="mis_solicitudes"),
    path("detalle_solicitud/<int:solicitud_id>/", views.detalle_solicitud, name="detalle_solicitud"),
    # Vistas Administradores
        # Empleados
    path("listar_empleados/", views.listar_empleados, name="listar_empleados"),
    path("crear_empleado/", views.crear_empleado, name="crear_empleado"),
    path("editar_empleado/<int:empleado_id>/", views.editar_empleado, name="editar_empleado"),
    path("eliminar_empleado/<int:empleado_id>/", views.eliminar_empleado, name="eliminar_empleado"),
        # Areas
    path("listar_areas/", views.listar_areas, name="listar_areas"),
    path("crear_area/", views.crear_area, name="crear_area"),
    path("editar_area/<int:area_id>/", views.editar_area, name="editar_area"),
    path("eliminar_area/<int:area_id>/", views.eliminar_area, name="eliminar_area"),
        # Examenes
    path("listar_examenes_admin/", views.listar_examenes_admin, name="listar_examenes_admin"),
    path("crear_examen/", views.crear_examen, name="crear_examen"),
    path("editar_examen/<int:examen_id>/", views.editar_examen, name="editar_examen"),
    path("eliminar_examen/<int:examen_id>/", views.eliminar_examen, name="eliminar_examen"),
        # Clientes
    path("listar_clientes/", views.listar_clientes, name="listar_clientes"),
    path("editar_cliente/<int:cliente_id>/", views.editar_cliente, name="editar_cliente"),
    path("eliminar_cliente/<int:cliente_id>/", views.eliminar_cliente, name="eliminar_cliente"),
]

