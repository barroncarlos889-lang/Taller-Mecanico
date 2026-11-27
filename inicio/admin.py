from django.contrib import admin
from .models import Cliente, Vehiculo, Servicio, SolicitudCita

admin.site.register(Cliente)
admin.site.register(Vehiculo)
admin.site.register(Servicio)

@admin.register(SolicitudCita)
class SolicitudCitaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'telefono', 'servicio_solicitado', 'fecha_preferida', 'hora_preferida', 'estado')
    list_filter = ('estado', 'servicio_solicitado', 'fecha_preferida')
    search_fields = ('nombre', 'telefono', 'placas')
