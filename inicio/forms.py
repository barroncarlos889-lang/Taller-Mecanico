from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.core.exceptions import ValidationError


class StaffAuthenticationForm(AuthenticationForm):
    def confirm_login_allowed(self, user):
        super().confirm_login_allowed(user)
        if not user.is_staff:
            raise ValidationError(
                'Esta cuenta no tiene acceso al sistema del personal.',
                code='staff_required',
            )


from .models import SolicitudCita
from django.utils import timezone


class SolicitudCitaForm(forms.ModelForm):
    class Meta:
        model = SolicitudCita
        fields = [
            'nombre', 'telefono', 'marca_vehiculo', 'modelo_vehiculo',
            'placas', 'servicio_solicitado', 'fecha_preferida',
            'hora_preferida', 'comentarios'
        ]
        widgets = {
            'fecha_preferida': forms.DateInput(attrs={'type': 'date'}),
            'hora_preferida': forms.TimeInput(attrs={'type': 'time'}),
            'comentarios': forms.Textarea(attrs={'rows': 4}),
        }

    def clean_fecha_preferida(self):
        fecha = self.cleaned_data['fecha_preferida']
        if fecha < timezone.localdate():
            raise ValidationError('La fecha no puede ser anterior a hoy.')
        return fecha
