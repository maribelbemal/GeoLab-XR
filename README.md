# GeoLab XR · Visor de curvas y superficies

**XR-EDU** - Integración curricular de la realidad extendida en ingeniería civil, edificación, arquitectura y patrimonio construido.
Proyecto de Innovación Docente 2026 · Universidad de Granada

**Autores:** M. I. Berenguer Maldonado | E. García Macías

🌐 **[Abrir la aplicación web — GeoLab XR](https://maribelbemal.github.io/GeoLab-XR/)**

Laboratorio de geometría para ver, recorrer y manipular curvas y superficies en 3D, en realidad aumentada y en realidad mixta. Funciona en el navegador del ordenador, del móvil y de las **Meta Quest 3**, sin instalar nada ni crear ninguna cuenta. La idea de fondo: **calcular en papel y comprobar en el espacio**.

## ¿Qué permite hacer?

- **Representar curvas y superficies** dadas de forma implícita o parametrizada, escribiendo las fórmulas como en cualquier programa (`x^2`, `sen(t)`, `cos(t)`, `exp(x)`, `sqrt(x)`, `pi`…).
- **Analizar curvas:** rectas tangente y normal, puntos singulares, vector tangente ∇F × ∇G de una curva intersección, triedro de Frenet con curvatura y torsión, rectas y planos del triedro (osculador, normal y rectificante) y longitud de la curva.
- **Analizar superficies:** plano tangente y recta normal, vectores φ_u y φ_v, curvas coordenadas, elemento de área, cortes con planos y familias de secciones.
- **Construir superficies paso a paso:** de revolución, de traslación y regladas, viendo cómo se mueven sus curvas generadoras.
- **Comprobar los cálculos:** las derivadas en general y su valor en el punto solo aparecen al marcar “*Comprobar mis cálculos*”, para que el alumnado calcule primero.
- **Compartir vistas:** el botón **Enlace** copia la dirección de la vista actual (objeto, punto y herramientas activadas). Los cuadernos usan enlaces cortos con QR, como `?act=A7`.

## Objetos incluidos

| | Implícitas | Parametrizadas |
|---|---|---|
| **Curvas** | En el plano, `f(x, y) = 0`: cónicas, lemniscata, folium de Descartes, cardioide… En el espacio, como intersección `F = 0`, `G = 0`: curva de Viviani, bóveda de arista… | En el plano y en el espacio, `α(t)`: cicloide, astroide, cardioide, hélice, cúbica alabeada, nudo de trébol… |
| **Superficies** | `F(x, y, z) = 0`: todas las cuádricas y el toro | General `φ(u, v)` (esfera, toro, helicoide, banda de Möbius…), **de revolución**, **de traslación** φ(u,v) = α(u) + β(v) − P₀ y **regladas** φ(u,v) = α(u) + v·g(u) |

Los ejes siguen el convenio de clase: sistema **dextrógiro** con *z* hacia arriba, *x* rojo, *y* verde y *z* azul, con una marca en cada unidad.

## Modos de visualización

- **3D:** navegador del ordenador o del móvil, sin gafas.
- **Gafas (Meta Quest 3):** realidad mixta con WebXR; la figura aparece sobre la mesa del aula y se puede agrandar hasta meterse dentro.
- **AR móvil:** en Android, la figura se coloca sobre la mesa con WebXR; en iPhone y iPad se abre en AR Quick Look (instantánea en USDZ, sin edición).
- **AR tarjeta:** la figura aparece encima de una tarjeta impresa que el alumno sostiene en la mano y la sigue al moverla. Funciona en Android, iPhone y ordenador.
- **Webcam:** la figura sobre la imagen de la cámara del ordenador.

Para usar las gafas, abre el [enlace de la aplicación](https://maribelbemal.github.io/GeoLab-XR/) en Meta Quest Browser y pulsa **Gafas**.

## Controles en Quest

- **Gatillo** sobre un botón: pulsarlo.
- **Gatillo mantenido** sobre la cabecera del menú: mover el menú.
- **Gatillo mantenido** sobre la figura: girarla.
- **Agarre lateral:** desplazar la figura.
- **Joysticks:** rotar (izquierdo) y cambiar el tamaño (derecho).
- **A o X:** traer el menú delante de ti.

## Tarjetas para AR

1. Imprime `docs/tarjetas_ar.pdf` a tamaño real (100 %, sin “*Ajustar a la página*”) y recorta las tarjetas: salen 20 por hoja y cada cuadrado negro debe medir 4 cm.
2. Pulsa **AR tarjeta** y pon la tarjeta delante de la cámara, sin tapar el cuadrado negro con los dedos.
3. Con **Tamaño − / +** cambias la escala de la figura.

La detección usa [js-aruco2](https://github.com/damianofalcioni/js-aruco2) (licencia MIT).

## Materiales docentes

Cuadernos de actividades listos para imprimir (LaTeX y PDF). Cada actividad combina cálculo en papel y comprobación con GeoLab XR, y lleva un código QR que abre el objeto con la herramienta preparada.

| Cuaderno | Contenido |
|---|---|
| Curvas y superficies implícitas | 10 actividades: cónicas del cono, curvas implícitas, cortes de cuádricas, plano tangente y curvas intersección. |
| Curvas y superficies parametrizadas | 11 actividades: curvas planas y del espacio, triedro de Frenet, superficies generales, de traslación, de revolución y regladas, con una parte para explorar con las gafas. |
| Taller completo (modelos A, B y C) | Tres cuadernos con las mismas 11 actividades sobre objetos distintos, para una sesión de 2 horas. |

Las soluciones no están en este repositorio.

## Contenido del repositorio

| Carpeta | Qué contiene |
|---|---|
| `docs/` | Aplicación web (HTML + JavaScript, sin dependencias). Es la carpeta que publica GitHub Pages. Incluye `tarjetas_ar.pdf`. |
| `taller/implicitas/` | Cuaderno de curvas y superficies implícitas (.tex y .pdf). |
| `taller/parametricas/` | Cuaderno de curvas y superficies parametrizadas (.tex y .pdf). |
| `taller/completo/` | Taller completo: modelos A, B y C (.tex y .pdf). |
| `taller/` | Lo que comparten: el estilo `xredu.sty`, las tarjetas AR y los generadores (`generar_modelos.py` crea los cuadernos y los enlaces de los QR; `generar_tarjetas.py`, las tarjetas). |
| `tests/` | Pruebas automáticas. |

## Ejecutar localmente

No necesita instalación: `python3 -m http.server 8000 --directory docs` y abre <http://localhost:8000>. Para las pruebas automáticas, `npm test` (Node.js 22 o superior). La publicación web se hace con GitHub Pages desde la carpeta `docs/` de la rama `main`: cada cambio se publica solo en 1 o 2 minutos.

## Alcance y limitaciones

Prototipo de investigación y docencia. Los cálculos se hacen de forma simbólica y numérica en el navegador; los valores que muestra la aplicación sirven para comprobar, no sustituyen al razonamiento. Se ha probado en el ordenador y con pruebas automáticas; antes de un taller conviene hacer una prueba completa en las gafas y en los móviles del aula.

Desarrollado con WebGL, WebXR y js-aruco2, a partir de la versión anterior Surface Lab.

## Licencia

- **Aplicación** (`docs/`, `tests/`): © 2026 M. I. Berenguer Maldonado y E. García Macías. Licencia [MIT](LICENSE).
- **Materiales docentes** (`taller/`): © 2026 M. I. Berenguer Maldonado. Licencia [Creative Commons BY-NC-SA 4.0](LICENCIA-MATERIALES.md).

---

*Desarrollo asistido por Claude (Anthropic), bajo la dirección y autoría de M. I. Berenguer Maldonado y E. García Macías.*
