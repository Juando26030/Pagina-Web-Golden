# Golden Logísticas - Página Web Profesional V2.0

## 🎉 Características Principales

### Diseño y UX
- ✅ **Diseño moderno y dinámico** con transiciones fluidas entre secciones
- ✅ **Tipografía profesional**: Poppins para títulos, Inter para contenido
- ✅ **Paleta de colores actualizada**: Azul oscuro (#0f153d) + Dorado (#e4c06d)
- ✅ **100% Responsive** adaptado a móviles, tablets y desktop
- ✅ **Animaciones sutiles** que mejoran la experiencia sin distraer

### Componentes Interactivos
- ✅ **Carrusel de Servicios**: Muestra 3 servicios por vista con controles y navegación por puntos
- ✅ **Carrusel de Clientes**: Presenta clientes con logo + descripción
- ✅ **Botón flotante de WhatsApp**: Acceso directo a chat de negocios
- ✅ **Galería de eventos** con efectos hover y overlays informativos
- ✅ **Estadísticas animadas** destacando 25 años de experiencia

### Optimizaciones
- ✅ **Secciones fluidas** sin separaciones bruscas
- ✅ **Header con efecto glassmorphism** que cambia al hacer scroll
- ✅ **Badge de aniversario** destacando 25 años de excelencia
- ✅ **Redes sociales** integradas en footer y botones flotantes opcionales

---

## 📁 Estructura de Archivos

```
Pagina web/
├── header-v2.html       # Header con navegación moderna
├── body-v2.html         # Contenido principal con carruseles
├── footer-v2.html       # Footer con WhatsApp flotante
├── index-completo.html  # Plantilla para integración completa
└── README.md           # Este archivo
```

---

## 🚀 Instrucciones de Implementación

### Opción 1: Código Personalizado (Tu caso)

Tu plataforma permite agregar código HTML, JavaScript y CSS personalizado. Sigue estos pasos:

1. **Copia el Header**
   - Abre `header-v2.html`
   - Copia TODO el contenido (desde `<style>` hasta `</script>`)
   - Pégalo en la sección "Header Code" de tu plataforma

2. **Copia el Body**
   - Abre `body-v2.html`
   - Copia TODO el contenido
   - Pégalo en la sección "Body Code" de tu plataforma

3. **Copia el Footer**
   - Abre `footer-v2.html`
   - Copia TODO el contenido
   - Pégalo en la sección "Footer Code" de tu plataforma

### Opción 2: Archivo Único (Para sitios estáticos)

Si prefieres un solo archivo HTML:

1. Abre `index-completo.html`
2. Reemplaza los comentarios con el contenido de cada archivo
3. Sube el archivo a tu hosting

---

## ⚙️ Personalización Requerida

### 1. Imágenes
Reemplaza los placeholders por tus imágenes reales:

**Servicios** (en body-v2.html, líneas ~200-300):
```html
<!-- Busca y reemplaza -->
<img src="https://via.placeholder.com/400x300/0f153d/e4c06d?text=Acreditaciones" 
     alt="Acreditaciones Profesionales">
<!-- Por -->
<img src="/ruta/a/tu/imagen-acreditaciones.jpg" 
     alt="Acreditaciones Profesionales">
```

**Clientes** (en body-v2.html, líneas ~400-500):
```html
<!-- Busca y reemplaza -->
<img src="https://via.placeholder.com/250x100/ffffff/0f153d?text=Ecopetrol" 
     alt="Ecopetrol">
<!-- Por -->
<img src="/ruta/a/logo-ecopetrol.png" 
     alt="Ecopetrol">
```

**Galería** (en body-v2.html, líneas ~550-650):
```html
<!-- Busca y reemplaza -->
<img src="https://via.placeholder.com/400x300/0f153d/e4c06d?text=Evento+1" 
     alt="Evento Corporativo">
<!-- Por -->
<img src="/ruta/a/evento-congreso-2025.jpg" 
     alt="Evento Corporativo">
```

### 2. Información de Contacto

**WhatsApp** (en footer-v2.html, línea ~30):
```html
<!-- Actualiza con tu número real de WhatsApp Business -->
<a href="https://wa.me/573001234567?text=Hola..." 
```

**Teléfono** (en footer-v2.html, línea ~450):
```html
<a href="tel:+573001234567">+57 300 123 4567</a>
```

**Email** (en footer-v2.html, línea ~460):
```html
<a href="mailto:contacto@goldenlogisticas.com">contacto@goldenlogisticas.com</a>
```

**Redes Sociales** (actualiza con tus URLs reales):
- Facebook: https://www.facebook.com/goldeneventosylogistica25/
- Instagram: https://www.instagram.com/golden_eventosylog/
- LinkedIn: (añade tu URL)
- YouTube: (añade tu URL)

### 3. Contenido de Servicios y Clientes

Edita las descripciones en `body-v2.html` para reflejar:
- Tus 6 servicios principales con descripciones reales
- Tus clientes más importantes con casos de uso específicos
- Eventos destacados con fechas y nombres reales

---

## 🎨 Paleta de Colores

```css
Dorado Principal:  #e4c06d
Azul Oscuro:       #0f153d
Blanco:            #ffffff
Fondo Claro:       #f8f9fa
Texto:             #333333
Texto Claro:       #666666
```

---

## 📱 Características Responsive

El diseño se adapta automáticamente a:

- **Desktop** (>1024px): 3 items por carrusel
- **Tablet** (768px-1024px): 2 items por carrusel
- **Mobile** (<768px): 1 item por carrusel

---

## 🎯 Elementos Clave para Actualizar

### Alta Prioridad
1. ✅ Número de WhatsApp Business
2. ✅ Imágenes de servicios (6 imágenes)
3. ✅ Logos de clientes (6+ logos)
4. ✅ Fotos de galería de eventos (6+ fotos)
5. ✅ Email y teléfono de contacto

### Media Prioridad
6. Descripciones de servicios personalizadas
7. Casos de éxito de clientes
8. Nombres y fechas de eventos en galería
9. Enlaces a redes sociales verificadas

### Baja Prioridad (opcional)
10. Logo de la empresa en formato PNG
11. Favicon personalizado
12. Videos de eventos (si deseas agregarlos)

---

## 🔧 Funcionalidades JavaScript

### Carruseles
- Navegación por botones (← →)
- Navegación por puntos (dots)
- Touch/Swipe compatible (móviles)
- Auto-play opcional (comentado por defecto)

### Header
- Cambia de opacidad al hacer scroll
- Menú hamburguesa responsive
- Smooth scroll a secciones

### Animaciones
- Fade-in para títulos
- Slide-up para cards
- Hover effects en todos los elementos interactivos

---

## 📊 Estadísticas Incluidas

- **25** Años de Experiencia
- **2,500+** Eventos Realizados
- **500K+** Asistentes Gestionados
- **98%** Satisfacción del Cliente

Actualiza estos números con tus cifras reales en `body-v2.html` (líneas ~350-380)

---

## 🌐 SEO y Metadata

Asegúrate de actualizar en `index-completo.html`:
```html
<title>Golden Logísticas | 25 Años de Excelencia...</title>
<meta name="description" content="Tu descripción aquí...">
<meta property="og:image" content="URL de imagen para redes sociales">
```

---

## 💡 Tips de Implementación

1. **Prueba en local primero**: Abre el HTML en un navegador antes de subir
2. **Usa imágenes optimizadas**: Máximo 200KB por imagen
3. **Formato recomendado**: JPG para fotos, PNG para logos
4. **Dimensiones sugeridas**:
   - Servicios: 800x600px
   - Logos clientes: 500x200px
   - Galería: 1200x900px

---

## 🆘 Soporte

Si tienes problemas con la implementación:
1. Verifica que copiaste TODO el código (incluyendo `<style>` y `<script>`)
2. Asegúrate de que las Google Fonts se carguen correctamente
3. Revisa la consola del navegador (F12) para ver errores

---

## 📝 Próximas Mejoras Recomendadas

- [ ] Formulario de contacto funcional
- [ ] Blog de noticias y casos de éxito
- [ ] Sección de testimonios de clientes
- [ ] Chat en vivo integrado
- [ ] Calendario de eventos públicos
- [ ] Portal de cliente (área privada)

---

## 🏆 Características Destacadas

✨ **Badge de 25 Años** con animación pulse
🎡 **Carruseles dinámicos** con 3 items por vista
📱 **WhatsApp flotante** siempre visible
🎨 **Diseño glassmorphism** en header
⚡ **Animaciones sutiles** en scroll
🌊 **Transiciones fluidas** entre secciones

---

**Versión**: 2.0  
**Fecha**: Febrero 2026  
**Diseñado para**: Golden Logísticas - 25 Años de Excelencia

---

¡Tu nueva página web está lista para impresionar! 🚀
