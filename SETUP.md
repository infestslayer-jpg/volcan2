# Setup local y sincronización con el asistente

## Flujo recomendado

```
┌─────────────────────┐                ┌───────────────────────┐
│  TU CARPETA LOCAL   │                │  PROYECTO DEL CHAT    │
│  ~/Proyectos/volcan │                │  (sandbox del AI)     │
│                     │                │                       │
│  Editas con:        │   📤 subes     │  Yo edito cuando me   │
│  - Cursor           │  ◄────────────┤  pides cambios        │
│  - VSCode           │                │                       │
│  - Otro AI          │   📥 descargas │  ZIP del proyecto     │
│  - Sublime          │  ◄────────────┤                       │
└─────────────────────┘                └───────────────────────┘
         │
         │ git push
         ▼
┌─────────────────────┐
│  GITHUB             │
│  /volcan2           │
└─────────────────────┘
```

## Setup inicial (una sola vez)

### 1. Extraer el ZIP a tu carpeta local

```bash
mkdir -p ~/Proyectos/volcan-site
cd ~/Proyectos/volcan-site
unzip ~/Downloads/volcan-export.zip
```

### 2. Montar la carpeta aquí en el chat

Para que YO pueda leer cambios que hagas con otras herramientas:

1. En el chat, abre el menú **Import** (botón "+" o "Importar" cerca del composer)
2. Click en **"Adjuntar carpeta local"** (o "Mount folder")
3. Selecciona `~/Proyectos/volcan-site`
4. Confirma

A partir de ahora, puedes decirme cosas como:
- "Lee `Volcan.html` que lo modifiqué"
- "Revisa los cambios que hice en `styles.css`"
- "¿Qué cambió en mi carpeta desde la última vez?"

Y yo leeré el estado actual con mis herramientas de lectura local.

### 3. Inicializar Git y conectar con GitHub

```bash
cd ~/Proyectos/volcan-site
git init
git branch -M main

# Crear rama nueva para no pisar el Django actual
git checkout -b frontend-cinematico

# Conectar con tu repo existente
git remote add origin https://github.com/infestslayer-jpg/volcan2.git

# Primer commit
git add .
git commit -m "Frontend cinematográfico v2 — diseño nuevo"
git push -u origin frontend-cinematico
```

Después podrás abrir un Pull Request en GitHub para revisar y mergear.

## Flujo de trabajo día a día

### Caso A — Quieres que YO haga cambios

1. Me los pides aquí en el chat con el detalle que necesites
2. Yo edito en este sandbox
3. Cuando te diga "listo", **descarga el archivo modificado**:
   - Click en el archivo en la barra de archivos
   - Click en "Download" / "Descargar"
   - Lo pegas en `~/Proyectos/volcan-site/` reemplazando el viejo

4. Commit + push a GitHub:
   ```bash
   git add Volcan.html styles.css
   git commit -m "Ajustes de hero (vía asistente)"
   git push
   ```

### Caso B — Modificas TÚ con otra herramienta

1. Editas en `~/Proyectos/volcan-site/` con Cursor, VSCode, otro AI, etc.
2. Guardas
3. Cuando vuelvas a mí, me dices:
   - "Lee `Volcan.html` que cambié" → leo el archivo completo
   - "Lee toda mi carpeta" → exploro y comparo
   - "Cambié el hero, revísalo y proponme ajustes"
4. Continuamos desde ese estado actualizado

### Caso C — Empezando una nueva sesión

Si vuelves un día/semana después:

1. Asegúrate de que la carpeta sigue **montada** (revisar en el menú de archivos del chat)
2. Si NO está montada: re-monta con el paso 2 del setup inicial
3. Tu primer mensaje conmigo:
   > "Lee Volcan.html, styles.css y volcan.js de mi carpeta para retomar"

Yo releo y nos ponemos en sintonía.

## Tip: trabajar en paralelo con otro AI

Si usas Cursor o Claude Code en tu local al mismo tiempo:

- **Pídeles cambios pequeños y específicos** (ej: "ajusta solo el hero")
- Cuando termines una tanda, **guardas y me avisas**
- Yo releo y opino o continúo desde ahí

Evita tenernos editando el MISMO archivo al mismo tiempo sin sync — vas a tener merge conflicts. Mejor: tú trabajas localmente o me trabajas a mí, no los dos al mismo file en paralelo.

## Servir el sitio localmente

```bash
cd ~/Proyectos/volcan-site
python3 -m http.server 8080
# o
npx serve .
```
Abre http://localhost:8080/Volcan.html

## ¿Y si quiero ver el sitio integrado con Django?

Una vez que estés contento con el frontend, los pasos para integrar:

1. Copiar `styles.css` → `static/css/volcan-v2.css`
2. Copiar `volcan.js` → `static/js/volcan-v2.js`
3. Copiar `assets/*` → `static/img/`
4. Convertir `Volcan.html` a un template Django:
   - Reemplazar `<link href="styles.css">` por `{% static 'css/volcan-v2.css' %}`
   - Reemplazar `<img src="assets/volcanito.png">` por `{% static 'img/volcanito.png' %}`
   - Conectar formulario a una view
   - Conectar datos de playas en vivo al modelo

Si quieres que te ayude con esto, dime cuando estemos en esa etapa.
