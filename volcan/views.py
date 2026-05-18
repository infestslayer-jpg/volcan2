from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import EstadoCombustible

CONTACTO = {
    "direccion": "Av. Montes Nº 101, Zona San Sebastián",
    "ciudad": "La Paz, Bolivia",
    "telefonos": ["2460441", "2460478"],
    "email": "administracion@eessvolcan.com",
    "horario_despacho": "24/7",
    "horario_admin": {
        "semana": "Lunes a Viernes: 8:30 – 12:30 · 14:30 – 18:30",
        "sabado": "Sábados: 9:00 – 13:00",
    },
}

def get_estado_playas():
    montes = EstadoCombustible.objects.filter(playa="montes").first()
    pando = EstadoCombustible.objects.filter(playa="pando").first()
    return montes, pando

def home(request):
    montes, pando = get_estado_playas()
    return render(request, "volcan/home.html", {
        "contacto": CONTACTO,
        "montes": montes,
        "pando": pando,
        "playas_list": [(montes, "Playa Montes"), (pando, "Playa Pando")],
    })

def servicios(request):
    return render(request, "volcan/servicios.html", {"contacto": CONTACTO})

def nosotros(request):
    return render(request, "volcan/nosotros.html", {"contacto": CONTACTO})

def contratos(request):
    return render(request, "volcan/contratos.html", {"contacto": CONTACTO})

def contacto(request):
    return render(request, "volcan/contacto.html", {"contacto": CONTACTO})

@login_required(login_url="/operador/login/")
def operador(request):
    montes = EstadoCombustible.objects.filter(playa="montes").first()
    pando = EstadoCombustible.objects.filter(playa="pando").first()
    mensaje = None

    if request.method == "POST":
        playa = request.POST.get("playa")
        obj = EstadoCombustible.objects.filter(playa=playa).first()
        if obj:
            obj.diesel_nivel = int(request.POST.get("diesel_nivel", 100))
            obj.diesel_estado = request.POST.get("diesel_estado", "lleno")
            obj.gasolina_nivel = int(request.POST.get("gasolina_nivel", 100))
            obj.gasolina_estado = request.POST.get("gasolina_estado", "lleno")
            obj.fila_diesel = request.POST.get("fila_diesel", "sin_fila")
            obj.fila_gasolina = request.POST.get("fila_gasolina", "sin_fila")
            obj.fila = request.POST.get("fila_diesel", "sin_fila")
            obj.save()
            mensaje = f"Playa {playa.capitalize()} actualizada correctamente"
            montes = EstadoCombustible.objects.filter(playa="montes").first()
            pando = EstadoCombustible.objects.filter(playa="pando").first()

    estado_choices = EstadoCombustible.ESTADO_CHOICES
    fila_choices = EstadoCombustible.FILA_CHOICES
    operador_playas = [
        (montes, "Playa Montes"),
        (pando, "Playa Pando"),
    ]
    return render(request, "volcan/operador.html", {
        "montes": montes,
        "pando": pando,
        "mensaje": mensaje,
        "estado_choices": estado_choices,
        "fila_choices": fila_choices,
        "operador_playas": operador_playas,
    })
