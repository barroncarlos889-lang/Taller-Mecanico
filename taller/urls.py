
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path
from inicio import views
from inicio.forms import StaffAuthenticationForm

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(
        template_name='login.html',
        authentication_form=StaffAuthenticationForm,
    ), name='login'),
    path('logout/', views.cerrar_sesion, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('admin/', admin.site.urls),
    path('', views.inicio, name='inicio'),
    path('solicitar-cita/', views.solicitar_cita, name='solicitar_cita'),
    path('solicitudes/', views.lista_solicitudes, name='lista_solicitudes'),

# CLIENTES
    path('clientes/', views.lista_clientes, name='lista_clientes'),
    path('clientes/editar/<int:id>/', views.editar_cliente, name='editar_cliente'),
    path('clientes/eliminar/<int:id>/', views.eliminar_cliente, name='eliminar_cliente'),


# VEHICULOS
path('vehiculos/', views.lista_vehiculos, name='lista_vehiculos'),
path('vehiculos/editar/<int:id>', views.editar_vehiculo, name='editar_vehiculo'),
path('vehiculos/eliminar/<int:id>', views.eliminar_vehiculo, name='eliminar_vehiculo'),

# SERVICIOS

path('servicios/', views.lista_servicios, name='lista_servicios'),
path('servicios/editar/<int:id>/', views.editar_servicio, name='editar_servicio'),
path('servicios/eliminar/<int:id>/', views.eliminar_servicio, name='eliminar_servicio'),

]
