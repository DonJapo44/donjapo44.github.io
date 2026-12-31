# Sitio personal de Javier Gómez Morales

Sitio estático publicado con GitHub Pages en https://donjapo44.github.io. No hay build: cada `.html` es una página autónoma que `support.js` renderiza en el navegador.

## Cómo trabajar

- Un cambio = una rama + un pull request contra `main`. Japo revisa y hace el merge; Claude nunca hace merge ni empuja directo a `main`.
- Nombres de rama por sección: `cinema/<slug>`, `notes/<slug>`, `research/<slug>`, `site/<slug>` para cambios generales.
- Japo escribe "merch" para referirse a merge.
- Cambia solo lo que se pidió. No reformatees ni reindentes páginas enteras: los diffs deben ser fáciles de revisar en GitHub.
- Un merge no significa que el cambio ya esté en línea: antes de decirlo, comprueba que la ejecución `pages build and deployment` del último commit de `main` terminó en `success`.

## Estructura

```
index.html              Portada (video de YouTube)
research.html           Research / Academia  → research/*.html
notes.html              Notes: Scientific Notes + Languages → Notes/*.html, Notes/Landau Mechanics/*.html
scenes-in-motion.html   Cine (índice)        → scenes-in-motion/*.html
support.js              Motor de render. NO borrar ni mover de la raíz.
theme.css, theme.js     Modo oscuro compartido (oscuro por defecto). NO borrar ni mover de la raíz.
images/                 UNA sola carpeta con TODAS las imágenes del sitio.
```

## Reglas comunes a todas las páginas

- Todo el contenido va dentro de `<x-dc> … </x-dc>`; fuentes y `<style>` dentro de `<helmet>`. Los estilos son inline.
- Rutas relativas: desde una subcarpeta se usa `../support.js`, `../images/…`, `../index.html`.
- `theme.css` remapea los colores `oklch(...)` inline exactos para el modo oscuro. Reutiliza las mismas cadenas de color que ya usan las páginas vecinas en vez de inventar nuevas.
- Para una página nueva, copia la página hermana más parecida y cambia solo el contenido.
- Los `{{ … }}` (p. ej. `{{ thumbW }}`, `{{ bgColor }}`) vienen del `<script type="text/x-dc">` al final de la página. No los reemplaces por valores fijos.
- Las páginas dependen de unpkg (React/Babel para `support.js`), Google Fonts y jsdelivr (MathJax).

## Scenes in Motion (reseñas de cine y series)

### Índice `scenes-in-motion.html`

- El índice muestra solo las reseñas del año en curso (2027), según la fecha de publicación de la reseña, no el año de la película. Los años anteriores están en `scenes-in-motion/<año>.html` y se enlazan desde **Former years**, el más reciente arriba.
- Dos listas: **Film** y **Series** (los documentales van en Film). La entrada más nueva va arriba de su lista. Si el año aún no tiene reseñas, va la línea "No reviews yet this year."; con la primera reseña, quítala y copia el bloque de la lista (Film o Series) de `scenes-in-motion/2026.html`, ajustando las rutas.
- Al cambiar de año: mueve las listas a `scenes-in-motion/<año>.html` (copia `2026.html`), agrega el año a Former years y cambia el enlace de regreso de esas reseñas a `← Scenes in Motion <año>`, que apunta a `<año>.html`.
- Cada entrada es un `<a href="scenes-in-motion/<slug>.html">` con: 🍿, miniatura de `images/`, título en itálica, año y →. Copia la entrada de arriba y ajusta `src`, `alt`, `object-position` (encuadre de la miniatura), título y año.

### Página de reseña `scenes-in-motion/<slug>.html`

Slug en minúsculas con guiones (`you-can-see-everything.html`). Copia `you-can-see-everything.html` (o una serie, p. ej. `pluribus.html`) y conserva este orden:

1. Barra superior con "cinema" resaltado y enlace `← Scenes in Motion` a `../scenes-in-motion.html` (en las reseñas de años anteriores, `← Scenes in Motion <año>` a `<año>.html`).
2. Línea neón en mayúsculas: `Film · Directed by <Director> · <Año>` (`Documentary · …` o `Series · Season N · <Año>` / `Series · <Show> · S2 E2 · <Año>` según el caso).
3. `<h1>` con el título y la animación `flick`.
4. Fecha de publicación en inglés (`November 30, 2026`) y la etiqueta `⚠ Spoilers`.
5. Imagen principal con pie: `Still from <em>Título</em> (Año). Image © <Fuente>. Used for commentary and analysis.` La fuente la indica Japo (FilmAffinity, IMDb, el estudio…).
6. Opcional: dedicatoria centrada en Newsreader itálica con la línea neón debajo, y/o reproductor de Spotify (`open.spotify.com/embed/track/<id>`), como en `you-can-see-everything.html` y `oasis.html`.
7. Párrafos de la reseña. El primero abre con letra capital azul neón (`<span style="float:left; … color:oklch(0.84 0.11 200) …">`), que debe coincidir con la primera letra del texto.
8. Pie con email y redes.

### Imágenes

- Van en `images/`, nunca en subcarpetas. Japo suele subirlas él; si falta una, pídela en vez de inventar el nombre.
- Convención habitual: `<Titulo>_Thumb.jpg` / `<Titulo>_thumbnail.jpg` para la miniatura del índice y otra imagen para el still de la reseña.
- Siempre con `alt` descriptivo.

### Estilo de redacción (las reseñas se publican en inglés)

Japo escribe el texto y Claude corrige ortografía y gramática sin cambiar su voz ni sus ideas. Si una frase es ambigua, pregunta antes de reinterpretarla y resume los cambios relevantes en el PR.

- "I believe" aparece **una sola vez** por reseña; las demás veces usa sinónimos ("In my view", "I suspect", "I would argue", "I think"…).
- Ninguna oración empieza con "And".
- Títulos de películas, series y obras en *itálica* (`<em>`).
- Para enlazar otra reseña del sitio, usa la URL publicada `https://donjapo44.github.io/scenes-in-motion/<slug>.html` y pon el enlace solo en el título.
- Cuando Japo pida textos en español (dedicatorias, etc.), respeta su orden de palabras exacto (p. ej. "hermoso ser humano", no "ser humano hermoso").
- Mientras no haya texto, se puede usar lorem ipsum como marcador.

## Notes

- La página `notes.html` se titula **Notes** y tiene dos partes: **Scientific Notes** (física y matemáticas) y **Languages** (idiomas). Cada nota nueva va en la parte que le corresponde.
- `scientific-notes.html` solo redirige a `notes.html` para no romper enlaces antiguos. NO borrar.
- El enlace de regreso de cada nota dice `← Notes`.
- Notas en `Notes/` con MathJax 3 (`tex-svg`, desde jsdelivr). Cada nota nueva se enlaza desde `notes.html`.
- Landau: las páginas son `Notes/Landau Mechanics/chapter-1.html` y `chapter-2.html`.
- Las gráficas SVG inline de `probability-distributions.html` se generan con `Notes/scripts/probability_distributions_plots.py` (marcadores `<!-- plot:NAME -->`). Regenera con el script en vez de editar el SVG a mano.

## Research

- `research.html` es el índice; las páginas de detalle van en `research/` (hoy `research/undergraduate-thesis.html`).
