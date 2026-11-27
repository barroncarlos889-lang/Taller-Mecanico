
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth import logout
from django.shortcuts import render, redirect, get_object_or_404
from .models import Cliente, Vehiculo, Servicio, SolicitudCita
from .forms import SolicitudCitaForm
from django.contrib import messages


staff_required = user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login',
)


def inicio(request):
    return render(request, 'inicio.html')

@staff_required
def dashboard(request):
    total_clientes = Cliente.objects.count()
    total_vehiculos = Vehiculo.objects.count()
    total_servicios = Servicio.objects.count()

    servicios_recientes = Servicio.objects.all().order_by('-fecha')[:5]
    solicitudes_pendientes = SolicitudCita.objects.filter(estado='Pendiente').count()
    solicitudes_recientes = SolicitudCita.objects.all()[:5]

    return render(request, 'dashboard.html', {
        'total_clientes': total_clientes,
        'total_vehiculos': total_vehiculos,
        'total_servicios': total_servicios,
        'servicios_recientes': servicios_recientes,
        'solicitudes_pendientes': solicitudes_pendientes,
        'solicitudes_recientes': solicitudes_recientes
    })

# CLIENTES

@staff_required
def lista_clientes(request):
    if request.method == 'POST':
        Cliente.objects.create(
            nombre=request.POST.get('nombre'),
            telefono=request.POST.get('telefono'),
            direccion=request.POST.get('direccion')
        )
        return redirect('lista_clientes')

    clientes = Cliente.objects.all()
    return render(request, 'clientes.html', {'clientes': clientes})


@staff_required
def editar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)

    if request.method == 'POST':
        cliente.nombre = request.POST.get('nombre')
        cliente.telefono = request.POST.get('telefono')
        cliente.direccion = request.POST.get('direccion')
        cliente.save()
        return redirect('lista_clientes')

    return render(request, 'editar_cliente.html', {'cliente': cliente})


@staff_required
def eliminar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)

    if request.method == 'POST':
        cliente.delete()

    return redirect('lista_clientes')


# VEHICULOS

@staff_required
def lista_vehiculos(request):
    if request.method == 'POST':
        Vehiculo.objects.create(
            cliente_id=request.POST.get('cliente'),
            marca=request.POST.get('marca'),
            modelo=request.POST.get('modelo'),
            año=request.POST.get('año'),
            placas=request.POST.get('placas')
        )
        return redirect('lista_vehiculos')

    vehiculos = Vehiculo.objects.all()
    clientes = Cliente.objects.all()

    return render(request, 'vehiculos.html', {
        'vehiculos': vehiculos,
        'clientes': clientes
    })


@staff_required
def editar_vehiculo(request, id):
    vehiculo = get_object_or_404(Vehiculo, id=id)
    clientes = Cliente.objects.all()

    if request.method == 'POST':
        vehiculo.cliente_id = request.POST.get('cliente')
        vehiculo.marca = request.POST.get('marca')
        vehiculo.modelo = request.POST.get('modelo')
        vehiculo.año = request.POST.get('año')
        vehiculo.placas = request.POST.get('placas')
        vehiculo.save()

        return redirect('lista_vehiculos')

    return render(request, 'editar_vehiculo.html', {
        'vehiculo': vehiculo,
        'clientes': clientes
    })


@staff_required
def eliminar_vehiculo(request, id):
    vehiculo = get_object_or_404(Vehiculo, id=id)

    if request.method == 'POST':
        vehiculo.delete()

    return redirect('lista_vehiculos')

# SERVICIOS
@staff_required
def lista_servicios(request):
    if request.method == 'POST':
        Servicio.objects.create(
            vehiculo_id=request.POST.get('vehiculo'),
            descripcion=request.POST.get('descripcion'),
            fecha=request.POST.get('fecha'),
            costo=request.POST.get('costo')
        )
        return redirect('lista_servicios')

    servicios = Servicio.objects.all()
    vehiculos = Vehiculo.objects.all()

    return render(request, 'servicios.html', {
        'servicios': servicios,
        'vehiculos': vehiculos
    })


@staff_required
def editar_servicio(request, id):
    servicio = get_object_or_404(Servicio, id=id)
    vehiculos = Vehiculo.objects.all()

    if request.method == 'POST':
        servicio.vehiculo_id = request.POST.get('vehiculo')
        servicio.descripcion = request.POST.get('descripcion')
        servicio.fecha = request.POST.get('fecha')
        servicio.costo = request.POST.get('costo')
        servicio.save()

        return redirect('lista_servicios')

    return render(request, 'editar_servicio.html', {
        'servicio': servicio,
        'vehiculos': vehiculos
    })


@staff_required
def eliminar_servicio(request, id):
    servicio = get_object_or_404(Servicio, id=id)

    if request.method == 'POST':
        servicio.delete()

    return redirect('lista_servicios')


@staff_required
def cerrar_sesion(request):
    if request.method == 'POST':
        logout(request)
    return redirect('inicio')



def solicitar_cita(request):
    if request.method == 'POST':
        form = SolicitudCitaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tu solicitud fue registrada. El taller se comunicará contigo para confirmar la cita.')
            return redirect('solicitar_cita')
    else:
        form = SolicitudCitaForm()
    return render(request, 'solicitar_cita.html', {'form': form})


@staff_required
def lista_solicitudes(request):
    if request.method == 'POST':
        solicitud = get_object_or_404(SolicitudCita, id=request.POST.get('solicitud_id'))
        nuevo_estado = request.POST.get('estado')
        if nuevo_estado in dict(SolicitudCita.ESTADOS):
            solicitud.estado = nuevo_estado
            solicitud.save(update_fields=['estado'])
            messages.success(request, 'El estado de la solicitud fue actualizado.')
        return redirect('lista_solicitudes')
    solicitudes = SolicitudCita.objects.all()
    return render(request, 'solicitudes.html', {'solicitudes': solicitudes})
