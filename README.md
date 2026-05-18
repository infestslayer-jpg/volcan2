# EESS Volcán — Frontend Cinematográfico

Sitio web de Estación de Servicios Volcán con diseño industrial cinematográfico moderno.

## Stack actual

- HTML / CSS / JavaScript vanilla (sin frameworks)
- Tipografía: Barlow Condensed + Barlow + JetBrains Mono (Google Fonts)
- Sin dependencias externas en runtime
- Funciona en cualquier servidor estático o sirviendo desde Django como template

## Archivos principales

```
volcan-site/
├── Volcan.html                          # Sitio principal (v2 — marca real)
├── Volcan v1 (industrial oscuro).html   # Variante v1 (preserved)
├── styles.css                           # CSS principal v2
├── styles-v1.css                        # CSS v1
├── volcan.js                            # JS principal (scenes, reveal, nav)
├── volcan-v1.js                         # JS v1
├── assets/                              # Imágenes (Volcanito, fotos, bg)
│   ├── volcanito.png
│   ├── volcanito_bidon.jpg
│   ├── hero_bg.jpg
│   └── …
├── README.md                            # Este archivo
└── SETUP.md                             # Cómo trabajar local + sync con AI
```

## Cómo abrirlo

Es HTML estático puro. Cualquiera de estas funciona:

**Doble click**
Abre `Volcan.html` directamente en el navegador.

**Servidor local (recomendado, evita CORS)**
```bash
# Python 3
python3 -m http.server 8080

# Node
npx serve

# PHP
php -S localhost:8080
```
Luego abrir http://localhost:8080/Volcan.html

## Integrar al Django actual

Mover los archivos al template y static folder:

```
templates/volcan/landing.html  ← Volcan.html (cambiar refs a {% static %})
static/css/volcan.css          ← styles.css
static/js/volcan.js            ← volcan.js
static/img/                    ← assets/
```

En `landing.html`:
```django
{% load static %}
<link rel="stylesheet" href="{% static 'css/volcan.css' %}">
<script src="{% static 'js/volcan.js' %}"></script>
<img src="{% static 'img/volcanito.png' %}" …>
```

## Sistema de fondo cinematográfico

El fondo cambia de "escena" según la sección visible. Está controlado por `volcan.js` con IntersectionObserver. Las variables CSS por escena viven en `styles.css` bajo `body[data-scene="..."]`.

Para agregar una sección nueva con su propia escena:
1. En HTML, agregar `data-scene-name="mi-escena"` a la `<section>`
2. En CSS, agregar bloque `body[data-scene="mi-escena"] { ... }` con las variables
3. En HTML, agregar `<div class="scene-dot" data-scene="mi-escena" data-label="..."></div>` al indicador lateral

## Tweaks visuales clave

- Paleta principal: `--azul`, `--rojo`, `--gold` (variables CSS en `:root`)
- Acentos tech: `--cyan`, `--magenta`, `--neon` (para bordes conic y aurora)
- Tipografía: `--font-display` (Barlow Condensed), `--font-body` (Barlow), `--font-mono` (JetBrains Mono)

## Próximos pasos sugeridos

- [ ] Reemplazar datos de ejemplo (% combustible, teléfonos, direcciones)
- [ ] Sumar el logo real en SVG (actualmente dibujado)
- [ ] Conectar `playas en vivo` a la BD real de Django
- [ ] Agregar más fotos reales de la estación
- [ ] Integrar formulario al backend de Django

---

Ver `SETUP.md` para el flujo de trabajo local + sync con el asistente.
