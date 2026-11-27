# Generated for the customer appointment request feature.
from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [('inicio', '0002_vehiculo_servicio')]
    operations = [
        migrations.CreateModel(
            name='SolicitudCita',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nombre', models.CharField(max_length=100)),
                ('telefono', models.CharField(max_length=20)),
                ('marca_vehiculo', models.CharField(max_length=60)),
                ('modelo_vehiculo', models.CharField(max_length=60)),
                ('placas', models.CharField(blank=True, max_length=15)),
                ('servicio_solicitado', models.CharField(choices=[('Mecánica general', 'Mecánica general'), ('Cambio de aceite', 'Cambio de aceite'), ('Diagnóstico', 'Diagnóstico'), ('Aire acondicionado', 'Aire acondicionado'), ('Otro', 'Otro')], max_length=40)),
                ('fecha_preferida', models.DateField()),
                ('hora_preferida', models.TimeField()),
                ('comentarios', models.TextField(blank=True)),
                ('estado', models.CharField(choices=[('Pendiente', 'Pendiente'), ('Confirmada', 'Confirmada'), ('Rechazada', 'Rechazada')], default='Pendiente', max_length=15)),
                ('fecha_registro', models.DateTimeField(auto_now_add=True)),
            ],
            options={'ordering': ['-fecha_registro']},
        ),
    ]
