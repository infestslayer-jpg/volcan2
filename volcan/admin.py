from django.contrib import admin

# Register your models here.

from .models import EstadoCombustible

@admin.register(EstadoCombustible)
class EstadoCombustibleAdmin(admin.ModelAdmin):
    list_display = ['playa', 'diesel_estado', 'diesel_nivel', 'gasolina_estado', 'gasolina_nivel', 'fila', 'actualizado']
    list_editable = ['diesel_estado', 'diesel_nivel', 'gasolina_estado', 'gasolina_nivel', 'fila']
