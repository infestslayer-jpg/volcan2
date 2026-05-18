from django.db import models

# Create your models here.

from django.db import models

class EstadoCombustible(models.Model):
    ESTADO_CHOICES = [
        ('lleno', 'Lleno'),
        ('medio', 'Medio'),
        ('bajo', 'Bajo'),
        ('agotado', 'Agotado'),
    ]
    FILA_CHOICES = [
        ('sin_fila', 'Sin fila'),
        ('fila_corta', 'Fila corta'),
        ('fila_larga', 'Fila larga'),
    ]
    PLAYA_CHOICES = [
        ('montes', 'Playa Montes'),
        ('pando', 'Playa Pando'),
    ]

    playa = models.CharField(max_length=10, choices=PLAYA_CHOICES)
    diesel_nivel = models.IntegerField(default=100, help_text='Nivel 0-100%')
    diesel_estado = models.CharField(max_length=10, choices=ESTADO_CHOICES, default='lleno')
    gasolina_nivel = models.IntegerField(default=100, help_text='Nivel 0-100%')
    gasolina_estado = models.CharField(max_length=10, choices=ESTADO_CHOICES, default='lleno')
    fila_diesel = models.CharField(max_length=10, choices=FILA_CHOICES, default='sin_fila', verbose_name='Fila Diesel')
    fila_gasolina = models.CharField(max_length=10, choices=FILA_CHOICES, default='sin_fila', verbose_name='Fila Gasolina')
    fila = models.CharField(max_length=10, choices=FILA_CHOICES, default='sin_fila', verbose_name='Fila general (deprecated)')
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Estado de combustible'
        verbose_name_plural = 'Estado de combustibles'

    def __str__(self):
        return f'{self.get_playa_display()} — actualizado {self.actualizado.strftime("%H:%M")}'
