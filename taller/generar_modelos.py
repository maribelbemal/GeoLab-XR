# Genera los cuadernos del taller a partir de las mismas actividades:
#   - modelos A, B y C (11 actividades cada uno, implícitas y paramétricas mezcladas);
#   - cuaderno de curvas y superficies implícitas y cuaderno de curvas y superficies paramétricas.
# Uso: python3 generar_modelos.py   → completo/modelo_A.tex, modelo_B.tex, modelo_C.tex,
#                                      implicitas/cuaderno_implicitas.tex, parametricas/cuaderno_parametricas.tex
# Cada actividad lleva un código QR con un enlace que abre GeoLab XR con ese objeto y esa herramienta.
import urllib.parse as up
from pathlib import Path

AQUI = Path(__file__).parent

BASE = 'https://maribelbemal.github.io/GeoLab-XR/?'
PI2 = '6.283185307179586'


def qr(query):
    """Enlace codificado para LaTeX (\\href y \\qrcode): % y & escapados."""
    q = up.quote(query, safe='=&,.*/()-')
    return q.replace('%', '\\%').replace('&', '\\&')


# --------------------------------------------------------------------------- datos de cada modelo
M = {
 'A': dict(
  icurve=dict(nombre='el folium de Descartes', eq='x^3+y^3=3xy', P=r'\left(\tfrac32,\ \tfrac32\right)', Pdec='(1{,}5;\\ 1{,}5)',
              link='modo=icurve&ejemplo=0&e.icurve-eq=x^3+y^3 = 3*x*y&dom=2.5&tangente=1&pt=1.5,1.5,0', escribe='x^3+y^3 = 3*x*y'),
  cuadrica=dict(nombre='un hiperboloide', eq='x^2+y^2-z^2=1', escribe='x^2+y^2-z^2 = 1',
                planos=['z=0', 'z=1', 'x=0', 'x=1', r'x=\tfrac32'], link='modo=implicit&ejemplo=2&familia=1&co=z'),
  tangente=dict(eq=r'\dfrac{x^2}{9}+\dfrac{y^2}{4}+z^2=1', escribe='x^2/9+y^2/4+z^2 = 1',
                punto=r'P=(2,\,1,\,z_0)\text{ con }z_0>0', calc=r'Calcula $z_0$, $\nabla F(P)$, el plano tangente y la recta normal en $P$.',
                pos=r'$x_0=2$ e $y_0=1$ (GeoLab XR calcula $z_0$)',
                pregunta=r'Rodea la figura. ¿El plano toca la superficie solo en $P$ o la atraviesa?',
                link='modo=implicit&ejemplo=1&tangente=1&nline=1&pt=2,1,0.5528'),
  inter=dict(F='x^2+y^2+z^2=4', G='(x-1)^2+y^2=1', Fe='x^2+y^2+z^2 = 4', Ge='(x-1)^2+y^2 = 1', nombres='una esfera y un cilindro',
             P=r'(1,\,1,\,\sqrt2)', pt='1, 1 y 1,414', pregunta=r'Esta curva se llama \emph{curva de Viviani}. Desmarca las superficies para verla sola: ¿qué forma tiene?',
             link='modo=scurve&ejemplo=0&tangente=1&pt=1,1,1.4142136'),
  plana=dict(nombre='la cicloide', alpha=r'\alpha(t)=(t-\sin(t),\ 1-\cos(t))', desc='la curva que describe un punto de una rueda de radio 1 al rodar',
             t0=r'\pi/2', intervalo=r'[0,\,2\pi]', pista=r'Usa que $1-\cos(t)=2\sin^2(t/2)$.',
             sing=r'¿En qué valores de $t$ se anula $\alpha^\prime(t)$? ¿Qué forma tiene la curva en esos puntos?',
             x='t-sin(t)', y='1-cos(t)', t1='2*pi', arcodec='0 y $2\\pi$',
             link='modo=curve&tipo=plano&ejemplo=4&arco=0,' + PI2),
  espacio=dict(nombre='una hélice', alpha=r'\alpha(t)=\left(2\cos(t),\ 2\sin(t),\ \tfrac t2\right)', t0=r'\pi/2', intervalo=r'[0,\,2\pi]',
               medida='una vuelta', recorre=r'¿Cambian $\kappa$ y $\tau$ al recorrer la curva? ¿Hacia dónde apunta siempre \vecN?',
               x='2*cos(t)', y='2*sin(t)', z='t/2', t='$t=\\pi/2$',
               link='modo=curve&tipo=espacio&ejemplo=0&e.curve-x=2*cos(t)&e.curve-y=2*sin(t)&e.curve-z=t/2&e.t-min=0&e.t-max=4*pi&t=0.125&frel=pO,pN,pR'),
  param=dict(nombre='una esfera', phi=r'\varphi(u,v)=(2\sin(u)\cos(v),\ 2\sin(u)\sin(v),\ 2\cos(u))', dom=r'u\in[0,\pi],\ v\in[0,2\pi]',
             uv=r'(u_0,v_0)=\left(\tfrac\pi3,\ \tfrac\pi4\right)', coord='¿Qué curvas de la superficie son $u=u_0$ y $v=v_0$? (piensa en la Tierra)',
             sing=r'Lleva $u_0$ a $0$. ¿Qué indica GeoLab XR? ¿Es la superficie o la parametrización la que tiene un problema en ese punto?',
             tipo='General', ej='Esfera', link='modo=parametric&tipo=general&ejemplo=0&tangente=1&coord=1&nline=1&pt=1.0471975512,0.7853981634,0'),
  tras=dict(a=r'\alpha(u)=(0,\ u,\ -u^2)', b=r'\beta(v)=(v,\ 0,\ v^2)', uv='(1,1)', ej='Paraboloide hiperbólico (Ej. 6.3.5)',
            link='modo=parametric&tipo=translation&ejemplo=0&tangente=1&pt=1,1,0'),
  rev=dict(alpha=r'\alpha(u)=(2+\cos(u),\ 0,\ \sin(u))', dom=r'u\in[0,2\pi]', que='la circunferencia de centro $(2,0,0)$ y radio 1 del plano $XZ$',
           pregunta=r'¿En qué puntos es vertical la normal? ¿Cómo es allí el plano tangente?', uv=r'\left(\tfrac\pi2,\ \tfrac\pi4\right)',
           link='modo=parametric&tipo=revolution&ejemplo=0&e.rev-x=2+cos(u)&e.rev-z=sin(u)&e.rev-u0=0&e.rev-u1=2*pi&tangente=1&pt=1.5707963268,0.7853981634,0'),
  reg=dict(alpha=r'\alpha(u)=(\cos(u),\ \sin(u),\ 0)', g=r'g(u)=(-\sin(u),\ \cos(u),\ 1)', eq='x^2+y^2-z^2=1', punto='(1,0,0)',
           extra='Por cada punto de esta superficie pasan \\emph{dos} rectas contenidas en ella. ¿Sabrías encontrar la otra que pasa por $(1,0,0)$?',
           link='modo=parametric&tipo=ruled&ejemplo=3&tangente=1&coord=1&pt=0,0,0'),
 ),
 'B': dict(
  icurve=dict(nombre='la cardioide', eq='(x^2+y^2-x)^2=x^2+y^2', P='(0,\\ 1)', Pdec='(0;\\ 1)',
              link='modo=icurve&ejemplo=7&tangente=1&pt=0,1,0', escribe='(x^2+y^2-x)^2 = x^2+y^2'),
  cuadrica=dict(nombre='un paraboloide', eq='z=x^2-y^2', escribe='z = x^2-y^2',
                planos=['z=1', 'z=0', 'z=-1', 'x=0', 'x=1'], link='modo=implicit&ejemplo=6&familia=1&co=z'),
  tangente=dict(eq='z=x^2+y^2', escribe='z = x^2+y^2', punto='P=(1,\\,1,\\,2)',
                calc=r'Comprueba que $P$ está en la superficie y calcula $\nabla F(P)$ (con $F=x^2+y^2-z$), el plano tangente y la recta normal en $P$.',
                pos=r'$x_0=1$ e $y_0=1$',
                pregunta=r'Rodea la figura. ¿El plano queda por debajo de la superficie, por encima, o la atraviesa?',
                link='modo=implicit&ejemplo=5&tangente=1&nline=1&pt=1,1,2'),
  inter=dict(F='x^2+y^2=1', G='z=x+y', Fe='x^2+y^2 = 1', Ge='z = x+y', nombres='un cilindro y un plano',
             P='(1,\\,0,\\,1)', pt='1, 0 y 1', pregunta='¿Qué tipo de curva es la intersección de un cilindro con un plano inclinado? ¿Es plana?',
             link='modo=scurve&ejemplo=4&tangente=1&pt=1,0,1'),
  plana=dict(nombre='la astroide', alpha=r'\alpha(t)=(\cos^3(t),\ \sin^3(t))', desc='una curva con cuatro picos',
             t0=r'\pi/4', intervalo=r'[0,\,\pi/2]', pista=r'Comprueba que $\|\alpha^\prime(t)\|=3\,|\sin(t)\cos(t)|$. ¿Cuánto mide entonces la curva entera?',
             sing=r'¿En qué valores de $t$ se anula $\alpha^\prime(t)$? ¿Qué pasa en esos puntos con la recta tangente?',
             x='cos(t)^3', y='sin(t)^3', t1='pi/2', arcodec='0 y $\\pi/2$',
             link='modo=curve&tipo=plano&ejemplo=6&e.pc-x=cos(t)^3&e.pc-y=sin(t)^3&e.pc-t0=0&e.pc-t1=2*pi&t=0.125&arco=0,1.5707963267948966'),
  espacio=dict(nombre='una curva alabeada', alpha=r'\alpha(t)=\left(t,\ t^2,\ \tfrac23\,t^3\right)', t0='1', intervalo='[0,\\,1]',
               medida='el tramo', recorre=r'Recorre la curva. ¿Son constantes $\kappa$ y $\tau$? ¿Qué relación observas entre ellas?',
               x='t', y='t^2', z='2*t^3/3', t='$t=1$',
               link='modo=curve&tipo=espacio&ejemplo=3&e.curve-x=t&e.curve-y=t^2&e.curve-z=2*t^3/3&e.t-min=-1.5&e.t-max=1.5&t=0.8333333333333334&frel=pO,pN,pR'),
  param=dict(nombre='un cilindro', phi=r'\varphi(u,v)=(\cos(u),\ \sin(u),\ v)', dom=r'u\in[0,2\pi],\ v\in[0,3]',
             uv=r'(u_0,v_0)=\left(\tfrac\pi4,\ 1\right)', coord='¿Qué curvas de la superficie son $u=u_0$ y $v=v_0$?',
             sing=r'¿Hay algún punto donde $\varphi_u\times\varphi_v$ se anule? ¿Qué relación hay entre la normal y el eje del cilindro?',
             tipo='General', ej='Cilindro',
             link='modo=parametric&tipo=general&ejemplo=3&e.param-x=cos(u)&e.param-y=sin(u)&e.param-z=v&e.u-min=0&e.u-max=2*pi&e.v-min=0&e.v-max=3&tangente=1&coord=1&nline=1&pt=0.7853981634,1,0'),
  tras=dict(a=r'\alpha(u)=(u,\ 0,\ u^2)', b=r'\beta(v)=(0,\ v,\ 0)', uv='(1,1)', ej='Cilindro parabólico',
            link='modo=parametric&tipo=translation&ejemplo=4&e.tr-ax=u&e.tr-ay=0&e.tr-az=u^2&e.tr-u0=-1.5&e.tr-u1=1.5&e.tr-bx=0&e.tr-by=v&e.tr-bz=0&e.tr-v0=-1.5&e.tr-v1=1.5&tangente=1&pt=1,1,0'),
  rev=dict(alpha=r'\alpha(u)=(u,\ 0,\ u^2)', dom=r'u\in[0,\tfrac32]', que='la parábola $z=x^2$ del plano $XZ$',
           pregunta=r'¿Qué ocurre con $\varphi_u\times\varphi_v$ en el vértice ($u=0$)? ¿Tiene la superficie un pico ahí, o es un problema de la parametrización?',
           uv='(1,\\ 0)',
           link='modo=parametric&tipo=revolution&ejemplo=4&e.rev-x=u&e.rev-z=u^2&e.rev-u0=0&e.rev-u1=1.5&tangente=1&pt=1,0,0'),
  reg=dict(alpha=r'\alpha(u)=(0,\ 0,\ u)', g=r'g(u)=(\cos(u),\ \sin(u),\ 0)', eq=r'y\cos(z)=x\sin(z)', punto=r'\left(\tfrac12,0,0\right)',
           extra='Esta superficie se llama \\emph{helicoide}. ¿Dónde la has visto en arquitectura?',
           link='modo=parametric&tipo=ruled&ejemplo=0&e.rg-ax=0&e.rg-ay=0&e.rg-az=u&e.rg-u0=0&e.rg-u1=2*pi&e.rg-gx=cos(u)&e.rg-gy=sin(u)&e.rg-gz=0&e.rg-v0=-1&e.rg-v1=1&tangente=1&coord=1&pt=0,0.5,0'),
 ),
 'C': dict(
  icurve=dict(nombre='una cúbica con un lazo', eq='y^2=x^3+x^2', P='(3,\\ 6)', Pdec='(3;\\ 6)',
              link='modo=icurve&ejemplo=0&e.icurve-eq=y^2 = x^3 + x^2&dom=7&tangente=1&pt=3,6,0', escribe='y^2 = x^3 + x^2'),
  cuadrica=dict(nombre='un hiperboloide', eq='x^2+y^2-z^2=-1', escribe='x^2+y^2-z^2 = -1',
                planos=['z=0', 'z=1', 'z=2', 'x=0', 'x=2'], link='modo=implicit&ejemplo=3&familia=1&co=z'),
  tangente=dict(eq='x^2+y^2-z^2=1', escribe='x^2+y^2-z^2 = 1', punto='P=(1,\\,1,\\,1)',
                calc=r'Comprueba que $P$ está en la superficie y calcula $\nabla F(P)$, el plano tangente y la recta normal en $P$.',
                pos=r'$x_0=1$ e $y_0=1$ (si sale $z_0<0$, pulsa $+$ en $z_0$)',
                pregunta=r'Rodea la figura. ¿El plano toca la superficie solo en $P$ o la atraviesa? ¿Qué forma tiene la intersección del plano con la superficie?',
                link='modo=implicit&ejemplo=2&tangente=1&nline=1&pt=1,1,1'),
  inter=dict(F='y^2+z^2=1', G='x^2+z^2=1', Fe='y^2+z^2 = 1', Ge='x^2+z^2 = 1', nombres='dos cilindros perpendiculares',
             P=r'\left(\tfrac35,\,\tfrac35,\,\tfrac45\right)', pt='0,6, 0,6 y 0,8',
             pregunta=r'Esta figura (dos bóvedas de cañón que se cruzan) se llama \emph{bóveda de arista}. ¿Qué forma tienen las curvas de intersección? ¿Son planas?',
             link='modo=scurve&ejemplo=1&tangente=1&pt=0.6,0.6,0.8'),
  plana=dict(nombre='la cardioide', alpha=r'\alpha(t)=(2\cos(t)-\cos(2t),\ 2\sin(t)-\sin(2t))', desc='la curva que describe un punto de una circunferencia que rueda alrededor de otra igual',
             t0=r'\pi/2', intervalo=r'[0,\,2\pi]', pista=r'Comprueba que $\|\alpha^\prime(t)\|^2=8-8\cos(t)=16\sin^2(t/2)$.',
             sing=r'¿En qué punto se anula $\alpha^\prime(t)$? ¿Qué forma tiene la curva allí?',
             x='2*cos(t)-cos(2*t)', y='2*sin(t)-sin(2*t)', t1='2*pi', arcodec='0 y $2\\pi$',
             link='modo=curve&tipo=plano&ejemplo=5&e.pc-x=2*cos(t)-cos(2*t)&e.pc-y=2*sin(t)-sin(2*t)&e.pc-t0=0&e.pc-t1=2*pi&t=0.25&arco=0,' + PI2),
  espacio=dict(nombre='una hélice', alpha=r'\alpha(t)=(3\cos(t),\ 3\sin(t),\ 4t)', t0='0', intervalo=r'[0,\,2\pi]',
               medida='una vuelta', recorre=r'¿Cambian $\kappa$ y $\tau$ al recorrer la curva? ¿Cómo gira el plano osculador?',
               x='3*cos(t)', y='3*sin(t)', z='4*t', t='$t=0$',
               link='modo=curve&tipo=espacio&ejemplo=0&e.curve-x=3*cos(t)&e.curve-y=3*sin(t)&e.curve-z=4*t&e.t-min=0&e.t-max=4*pi&t=0&frel=pO,pN,pR'),
  param=dict(nombre='un cono', phi=r'\varphi(u,v)=(v\cos(u),\ v\sin(u),\ v)', dom=r'u\in[0,2\pi],\ v\in[0,2]',
             uv=r'(u_0,v_0)=(0,\ 1)', coord='¿Qué curvas de la superficie son $u=u_0$ y $v=v_0$?',
             sing=r'¿Qué ocurre con $\varphi_u\times\varphi_v$ en el vértice ($v=0$)? ¿Tiene ahí la superficie plano tangente?',
             tipo='General', ej='Cono',
             link='modo=parametric&tipo=general&ejemplo=4&e.param-x=v*cos(u)&e.param-y=v*sin(u)&e.param-z=v&e.u-min=0&e.u-max=2*pi&e.v-min=0&e.v-max=2&tangente=1&coord=1&nline=1&pt=0,1,0'),
  tras=dict(a=r'\alpha(u)=(0,\ 2\cos(u),\ 2\sin(u))', b=r'\beta(v)=(v,\ 2,\ 0)', uv=r'\left(\tfrac\pi2,\ 1\right)', ej='Bóveda de cañón',
            link='modo=parametric&tipo=translation&ejemplo=3&tangente=1&pt=1.5707963268,1,0'),
  rev=dict(alpha=r'\alpha(u)=(\cosh(u),\ 0,\ u)', dom=r'u\in[-1{,}2;\ 1{,}2]', que='la catenaria $x=\\cosh(z)$ del plano $XZ$',
           pregunta=r"¿Cuál es la circunferencia más pequeña de la superficie (la ``\textit{cintura}'')? ¿Cómo es el plano tangente en sus puntos?",
           uv='(0,\\ 0)',
           link='modo=parametric&tipo=revolution&ejemplo=6&tangente=1&pt=0,0,0'),
  reg=dict(alpha=r'\alpha(u)=(u,\ u,\ 0)', g=r'g(u)=(1,\ -1,\ 4u)', eq='z=x^2-y^2', punto='(0,0,0)',
           extra='Por cada punto de esta superficie pasan \\emph{dos} rectas contenidas en ella. ¿Sabrías encontrar la otra que pasa por el origen?',
           link='modo=parametric&tipo=ruled&ejemplo=4&tangente=1&coord=1&pt=0,0,0'),
 ),
}

# --------------------------------------------------------------------------- texto común
INTRO = r"""
\section*{¿Qué vas a hacer y por qué?}
En clase dibujamos curvas y superficies en la pizarra, que es plana, y casi todo lo que sabemos de ellas sale de \emph{calcular}: derivadas, gradientes, productos vectoriales, integrales. En este taller vas a dar un paso más: \textbf{calcular en papel y después ver en el espacio} lo que has calculado. Con unas gafas de realidad mixta y el visor \textbf{GeoLab XR}, la figura aparece sobre la mesa del aula; puedes rodearla, girarla, cortarla con planos y ver tus vectores, rectas y planos como objetos de colores.

En cada actividad seguirás el mismo camino:
\begin{enumerate}[leftmargin=1.6em,itemsep=1pt]
  \item \textbf{Calcula} en papel lo que se pide.
  \item \textbf{Predice} qué deberías ver antes de mirar.
  \item \textbf{Comprueba} con GeoLab XR, en las gafas, el móvil o el ordenador.
  \item \textbf{Explica} con tus palabras qué has visto y si coincide con tu cálculo.
\end{enumerate}
Porque entender la forma es tan importante como saber calcularla: cuando ves que el plano que has calculado toca la superficie justo en un punto, o que el vector tangente que te ha salido sigue de verdad la curva, el cálculo deja de ser una receta y pasa a tener sentido.
"""

ORGANIZACION = r"""
\section*{Organización del taller}
Trabajaréis en \textbf{grupos}, con \textbf{unas gafas por grupo}. Quien no lleve las gafas en ese momento sigue la actividad con su \textbf{móvil} (\menu{AR móvil}, con la figura sobre la mesa, o \menu{AR tarjeta}, sobre una tarjeta en la mano) o con el \textbf{ordenador} (vista en 3D). Así todo el grupo ve la figura a la vez.

En las actividades verás dos iconos:\par\smallskip
\begin{tabular}{@{}cl@{}}
\papel & lo que tienes que hacer \textbf{a mano}, en papel;\\[6pt]
\gafas & lo que compruebas \textbf{con GeoLab XR}: en las gafas, el ordenador o el móvil.\\
\end{tabular}\par\smallskip
Organizaos como prefiráis: repartid los cálculos, turnaos con las gafas y comentad lo que veis. Lo importante es que, al terminar, \textbf{el cuaderno tenga resueltas todas las actividades}.

\begin{aviso}
\textbf{Seguridad y bienestar.} Usa las gafas sentado o de pie sin desplazarte, con espacio libre a tu alrededor. No las lleves más de 10--15 minutos seguidos; si notas mareo o cansancio visual, quítatelas y descansa. Límpialas con las toallitas antes de pasarlas.
\end{aviso}
"""

GUIA = r"""
\section*{Guía rápida de GeoLab XR}
\begin{minipage}[t]{0.70\linewidth}
\textbf{GeoLab XR} es el \textbf{visor de curvas y superficies} que usarás en el taller: una página web que se abre en el navegador de las gafas, del móvil o del ordenador, sin instalar nada ni crear ninguna cuenta. Para cada curva o superficie tiene varias \textbf{herramientas} (rectas tangentes, plano tangente, triedro de Frenet, cortes\dots). Se abre en:
\begin{center}\url{\appurlraw}\end{center}
\textbf{Cada actividad tiene un código QR}: escanéalo con el móvil y se abre el objeto con la herramienta ya preparada. En la barra de la derecha del dibujo eliges dónde verlo: \menu{3D} (en la pantalla), \menu{Gafas} (realidad mixta en las Meta Quest), \menu{AR móvil} (sobre la mesa) o \menu{AR tarjeta} (sobre una tarjeta en la mano).
\end{minipage}\hfill
\begin{minipage}[t]{0.26\linewidth}\centering
\vspace{2pt}\qrcode[height=2.6cm]{\appurlraw}\par{\scriptsize Página de inicio}
\end{minipage}

\medskip
\begin{tabularx}{\linewidth}{@{}>{\raggedright\arraybackslash\bfseries}p{4.1cm}X@{}}
\toprule
Dónde & Cómo se maneja\\\midrule
Gafas & Gatillo sobre un botón: pulsarlo. Gatillo mantenido sobre la figura: girarla. Botón lateral de agarre: desplazarla. Joystick: girar o cambiar el tamaño. Botón A o X: traer el menú delante de ti.\\
Móvil (\menu{AR móvil}) & Toca la mesa cuando aparezca el círculo para colocar la figura. Un dedo: girarla. Dos dedos: acercarla o alejarla. \menu{☰ Menú y herramientas} abre el menú.\\
Móvil (\menu{AR tarjeta}) & Sostén la tarjeta delante de la cámara sin tapar el cuadrado negro: la figura aparece encima y se mueve con ella. \menu{Tamaño − / +} cambia su tamaño.\\
Ordenador & Arrastra para girar, rueda para acercar, doble clic para elegir un punto.\\\bottomrule
\end{tabularx}

\textbf{Cómo se elige el objeto.} La portada tiene dos entradas, \menu{Curvas} y \menu{Superficies}. En cada una eliges el tipo en un cuadro con dos columnas, \menu{Implícitas} y \menu{Parametrizadas}; en curvas, \menu{En el plano} o \menu{En el espacio}; en superficies parametrizadas, \menu{General}, \menu{Revolución}, \menu{Traslación} o \menu{Regladas}. Escribe las fórmulas como en cualquier programa: \texttt{x\^{}2}, \texttt{2*x}, \texttt{sen(t)}, \texttt{cos(t)}, \texttt{exp(x)}, \texttt{log(x)}, \texttt{sqrt(x)}, \texttt{pi}.

\textbf{Herramientas.} Cada objeto tiene las suyas: rectas tangente y normal, vector tangente y plano normal, triedro de Frenet con sus rectas y planos, longitud de la curva, plano de corte y familia de secciones, plano tangente y recta normal, curvas coordenadas y construcción de superficies. \menu{Comprobar mis cálculos} muestra las derivadas en general y su valor en el punto: \textbf{márcalo solo después de haber hecho tu cálculo}. Los ejes son \textcolor{xaxisx}{$x$ rojo}, \textcolor{xaxisy}{$y$ verde} y \textcolor{xaxisz}{$z$ azul}, con una marca en cada unidad.
"""

CIERRE = r"""
\section*{Para terminar}
\begin{tarea}{Reflexión del grupo}
\begin{enumerate}[leftmargin=1.4em]
  \item ¿Qué resultado os sorprendió al verlo en el espacio, aunque lo hubierais calculado bien?
  \item ¿En qué actividad os ayudó más ver la figura? ¿En cuál no aportó mucho?
\end{enumerate}
\respuesta[2.6cm]
\end{tarea}
\licencia
\end{document}
"""


def act(n, titulo, cuerpo):
    return f"\n\\begin{{tarea}}{{Actividad {n}. {titulo}}}\n{cuerpo}\n\\end{{tarea}}\n"


ACTS = {}   # código corto → enlace completo (se escribe en docs/actividades.mjs)


def gafas(link, texto, codigo=None):
    """Línea GAFAS con un QR corto (?act=código) que la aplicación traduce al enlace completo."""
    link = link.replace('sin(', 'sen(')   # en la aplicación se escribe sen
    ACTS[codigo] = up.quote(link, safe='=&,.*/()-')
    return f"\\gafasqr{{act={codigo}}}{{{texto}}}\n"


# --------------------------------------------------------------------------- actividades
def a_cono(n, letra):
    """Cónicas en el cono (igual en los tres modelos)"""
    d = M[letra]
    return act(n, r'Todas las cónicas dentro de un cono $\;x^2+y^2=z^2$', r"""
\papel\ \textbf{(a)} Corta el cono con el plano $z=m\,x+k$. Sustituye y simplifica hasta obtener una ecuación en $x$ e $y$:
\respuesta[1.5cm]
\papel\ \textbf{(b)} Completa la tabla \emph{antes} de mirar.
\begin{center}
\begin{tabularx}{\linewidth}{|c|c|X|X|}
\hline\rowcolor{xtealsoft}
$m$ & $k$ & \textbf{Cónica predicha} & \textbf{Observada}\\\hline
$0$ & $1$ & & \\\hline
$0{,}5$ & $1$ & & \\\hline
$1$ & $1$ & & \\\hline
$2$ & $1$ & & \\\hline
$0{,}5$ & $0$ & & \\\hline
$2$ & $0$ & & \\\hline
\end{tabularx}
\end{center}
""" + gafas('modo=implicit&ejemplo=4&corte=1&co=zx&cm=0.5&ck=1', codigo=letra+'1', texto=
            r"\menu{Superficies} $\to$ \menu{Implícitas}, ejemplo \menu{Cono}. Abre \menu{Plano de corte}, elige el plano $z=m\cdot x+k$ y ajusta $m$ y $k$. Rodea la figura para ver la sección.") + r"""
\textbf{(c)} ¿Qué relación entre la pendiente $m$ del plano y la de las generatrices del cono decide si sale elipse, parábola o hipérbola? ¿Qué ocurre cuando el plano pasa por el vértice?
\respuesta[1.8cm]""")

IMP = {
 'A': dict(
  icurve=dict(f='x^3+y^3-3xy', nombre='el \\textbf{folium de Descartes}',
              datos='una curva con un lazo en el primer cuadrante y una asíntota, la recta $x+y+1=0$'),
  tangente=dict(F=r'\dfrac{x^2}{9}+\dfrac{y^2}{4}+z^2-1', nombre=r'un \textbf{elipsoide} de semiejes 3, 2 y 1',
                calc=r'Calcula $z_0>0$ para que $P=(2,\,1,\,z_0)$ esté en el elipsoide. Calcula $\nabla F(x,y,z)$, $\nabla F(P)$, el plano tangente y la recta normal en $P$.'),
  inter=dict(F='x^2+y^2+z^2-4', G='(x-1)^2+y^2-1', Fn='la esfera de centro el origen y radio 2',
             Gn='el cilindro de radio 1 cuyo eje es la recta $x=1$, $y=0$', nombre=r'la \textbf{curva de Viviani}',
             pregunta=r'Desmarca las superficies para ver la curva sola. ¿Qué forma tiene? ¿En qué punto se corta a sí misma?'),
 ),
 'B': dict(
  icurve=dict(f='(x^2+y^2-x)^2-(x^2+y^2)', nombre='la \\textbf{cardioide}',
              datos='la curva con forma de corazón que describe un punto de una circunferencia que rueda alrededor de otra igual'),
  tangente=dict(F='x^2+y^2-z', nombre=r'un \textbf{paraboloide elíptico} (de revolución)',
                calc=r'Comprueba que $P=(1,\,1,\,2)$ está en el paraboloide. Calcula $\nabla F(x,y,z)$, $\nabla F(P)$, el plano tangente y la recta normal en $P$.'),
  inter=dict(F='x^2+y^2-1', G='z-x-y', Fn='el cilindro de radio 1 y eje $z$', Gn='el plano $z=x+y$', nombre='',
             pregunta=r'¿Qué tipo de curva es la intersección de un cilindro con un plano inclinado? ¿Es plana?'),
 ),
 'C': dict(
  icurve=dict(f='y^2-x^3-x^2', nombre='una \\textbf{cúbica nodal}',
              datos='una curva que forma un lazo entre $x=-1$ y $x=0$'),
  tangente=dict(F='x^2+y^2-z^2-1', nombre=r'un \textbf{hiperboloide de una hoja}',
                calc=r'Comprueba que $P=(1,\,1,\,1)$ está en el hiperboloide. Calcula $\nabla F(x,y,z)$, $\nabla F(P)$, el plano tangente y la recta normal en $P$.'),
  inter=dict(F='y^2+z^2-1', G='x^2+z^2-1', Fn='el cilindro de radio 1 y eje $x$', Gn='el cilindro de radio 1 y eje $y$',
             nombre=r'la \textbf{bóveda de arista} (dos bóvedas de cañón que se cruzan)',
             pregunta=r'¿Qué forma tienen las curvas de intersección? ¿Son planas? ¿En qué planos están?'),
 ),
}


def a_icurve(n, letra):
    """Curva implícita en el plano"""
    c = M[letra]['icurve']; d = IMP[letra]['icurve']
    return act(n, f'Una curva implícita en el plano: {c["nombre"]}', rf"""
Sea la curva $f(x,y)={d['f']}=0$, {d['nombre']}: {d['datos']}.

\papel\ \textbf{{(a)}} Comprueba que $P={c['P']}$ está en la curva. Calcula $\nabla f(x,y)$, $\nabla f(P)$ y las ecuaciones de las rectas tangente y normal en $P$.
\respuesta[2.8cm]
""" + gafas(c['link'], codigo=letra+'2', texto=rf"\menu{{Curvas}} $\to$ \menu{{Implícitas}} $\to$ \menu{{En el plano}}. Escribe \texttt{{{c['escribe'].replace('^', chr(92)+'^{}')}}}. Abre \menu{{Rectas tangente y normal}}, actívalas y pon el punto en ${c['Pdec']}$. Marca \menu{{Comprobar mis cálculos}}.") + r"""
\papel\ \textbf{(b)} Calcula $\nabla f(0,0)$. Lleva el punto al origen: ¿qué indica GeoLab XR? ¿Qué forma tiene la curva cerca de ese punto? ¿Por qué no hay una única recta tangente?
\respuesta[1.6cm]""")

def a_cuadrica(n, letra):
    """Cuádrica y cortes"""
    d = M[letra]
    c = d['cuadrica']
    filas = ''.join(f"${p}$ & & \\\\\\hline\n" for p in c['planos'])
    return act(n, f'Cortes de una cuádrica con planos: ${c["eq"]}$', rf"""
\papel\ \textbf{{(a)}} Sustituye cada plano en la ecuación, escribe la sección y di qué cónica es (o si es degenerada o vacía).
\begin{{center}}
\begin{{tabularx}}{{\linewidth}}{{|c|X|X|}}
\hline\rowcolor{{xtealsoft}}
\textbf{{Plano}} & \textbf{{Ecuación de la sección}} & \textbf{{Cónica}}\\\hline
{filas}\end{{tabularx}}
\end{{center}}
\papel\ \textbf{{(b)}} Con las secciones $z=k$ (para cualquier $k$) y $x=k$, ¿qué cuádrica es?
\respuesta[1.2cm]
""" + gafas(c['link'], codigo=letra+'3', texto=rf"\menu{{Superficies}} $\to$ \menu{{Implícitas}}. Escribe \texttt{{{c['escribe'].replace('^', chr(92)+'^{}')}}}. Abre \menu{{Plano de corte}} y activa \menu{{Familia de secciones}}: verás nueve secciones a la vez, de azul ($k$ menor) a rojo ($k$ mayor). Cambia el tipo de plano a $x=k$ y mueve un plano suelto para comprobar cada fila.") + r"""
\textbf{(c)} ¿Para qué planos sale una cónica degenerada? ¿Qué tienen de especial?
\respuesta[1.4cm]""")

def a_tangente(n, letra):
    """Plano tangente y recta normal"""
    c = M[letra]['tangente']; d = IMP[letra]['tangente']
    return act(n, 'Plano tangente y recta normal a una superficie implícita', rf"""
Sea la superficie $F(x,y,z)={d['F']}=0$, {d['nombre']}.

\papel\ \textbf{{(a)}} {d['calc']}
\respuesta[3.2cm]
""" + gafas(c['link'], codigo=letra+'4', texto=rf"\menu{{Superficies}} $\to$ \menu{{Implícitas}}. Escribe \texttt{{{c['escribe'].replace('^', chr(92)+'^{}')}}}. Abre \menu{{Plano tangente}}, actívalo, pon {c['pos']} y marca \menu{{Recta normal por P}}.") + rf"""
\begin{{center}}
\begin{{tabularx}}{{\linewidth}}{{|l|X|X|}}
\hline\rowcolor{{xtealsoft}}
 & \textbf{{Tu cálculo}} & \textbf{{GeoLab XR}}\\\hline
$\nabla F(P)$ & & \\[4pt]\hline
Plano tangente & & \\[4pt]\hline
Recta normal & & \\[4pt]\hline
\end{{tabularx}}
\end{{center}}
\textbf{{(b)}} {c['pregunta']}
\respuesta[1.4cm]""")

def a_inter(n, letra):
    """Curva intersección"""
    c = M[letra]['inter']; d = IMP[letra]['inter']
    nom = ': ' + d['nombre'] if d['nombre'] else ''
    return act(n, 'Una curva en el espacio como intersección de dos superficies', rf"""
Sea la curva intersección {('del ' + d['Fn'][3:]) if d['Fn'].startswith('el ') else ('de ' + d['Fn'])}, $F(x,y,z)={d['F']}=0$, y {d['Gn']}, $G(x,y,z)={d['G']}=0${nom}.

\papel\ \textbf{{(a)}} Comprueba que $P={c['P']}$ está en las dos superficies. Calcula $\nabla F(x,y,z)$, $\nabla G(x,y,z)$, $\nabla F(P)$, $\nabla G(P)$, el vector tangente $\nabla F(P)\times\nabla G(P)$, la recta tangente y el plano normal en $P$.
\respuesta[3.4cm]
""" + gafas(c['link'], codigo=letra+'5', texto=rf"\menu{{Curvas}} $\to$ \menu{{Implícitas}} $\to$ \menu{{En el espacio}}. Escribe las ecuaciones de las dos superficies. Abre \menu{{Vector tangente y plano normal}} y sitúa el punto en ({c['pt']}). Verás $\nabla F$ en azul, $\nabla G$ en naranja y $\nabla F\times\nabla G$ en rosa.") + rf"""
\textbf{{(b)}} ¿Por qué el vector tangente tiene que ser perpendicular a $\nabla F$ y a $\nabla G$ a la vez?
\respuesta[1.2cm]
\textbf{{(c)}} {d['pregunta']}
\respuesta[1.2cm]""")

ACTIVIDADES_IMPL = [a_cono, a_icurve, a_cuadrica, a_tangente, a_inter]


def modelo(letra):
    d = M[letra]
    out = [r"""\documentclass[11pt]{article}
\makeatletter\def\input@path{{../}}\makeatother   % xredu.sty está en la carpeta taller
\usepackage{xredu}
\cabecera{Curvas y superficies en realidad mixta · Modelo """ + letra + r"""}
\renewcommand{\respuesta}[1][2.2cm]{\par\noindent\rule{0pt}{\dimexpr #1*15/10\relax}\par}
\begin{document}
\portadamodelo{""" + letra + r"""}
\cajagrupo
""", INTRO, ORGANIZACION, GUIA, "\\newpage\n\\section*{Actividades}\n"]

    for k, f in enumerate(ACTIVIDADES_IMPL, 1):
        out.append(f(k, letra))
    for k, f in enumerate(ACTIVIDADES_PARAM[letra], len(ACTIVIDADES_IMPL) + 1):
        t = f(k)
        if k == 6:   # curva en el plano: recordatorio
            i = t.index('\n', t.index('\\begin{tarea}')) + 1
            t = t[:i] + RECORDATORIO_PLANO + '\n' + t[i:]
        out.append(t)
    out.append(CIERRE)
    return '\n'.join(out)


# --------------------------------------------------------------------------- actividades de curvas y superficies parametrizadas
# Las usan los modelos A, B y C (actividades 6 a 11) y el cuaderno de parametrizadas, con los mismos QR.

def _plana(n, letra, titulo, intro, t0, longitud, arco):
    c = M[letra]['plana']
    return act(n, titulo, rf"""
{intro}

\papel\ \textbf{{(a)}} Para $t_0={t0}$, calcula $\alpha(t_0)$, $\alpha^\prime(t_0)$, $\|\alpha^\prime(t_0)\|$ y las rectas tangente y normal en $\alpha(t_0)$.
\respuesta[2.6cm]
\papel\ \textbf{{(b)}} {longitud}
\respuesta[2.4cm]
""" + gafas(c['link'], codigo=letra + '6', texto=r"\menu{Curvas} $\to$ \menu{Parametrizadas} $\to$ \menu{En el plano}. Escribe $x(t)$ e $y(t)$ y el intervalo de $t$. Abre \menu{Rectas tangente y normal} y después \menu{Longitud de la curva} " + arco) + rf"""
\textbf{{(c)}} {c['sing']}
\respuesta[1.4cm]""")


def p_cicloide(n):
    return _plana(n, 'A', 'Una curva parametrizada en el plano: la cicloide',
                  r"Sea $\alpha(t)=(t-\sin(t),\ 1-\cos(t))$, $t\in[0,\,4\pi]$. Es la \textbf{cicloide}: la curva que describe un punto de una circunferencia de radio 1 que rueda sin deslizar sobre el eje $x$ (en ese intervalo, dos vueltas de la rueda).",
                  r"\pi/2",
                  r"Calcula la longitud del primer arco de la cicloide, $t\in[0,\,2\pi]$. Usa que $1-\cos(t)=2\sin^2(t/2)$.",
                  r"con $t_1=0$ y $t_2=2\pi$ (el tramo se resalta en amarillo).")


def p_astroide(n):
    return _plana(n, 'B', 'Una curva parametrizada en el plano: la astroide',
                  r"Sea $\alpha(t)=(\cos^3(t),\ \sin^3(t))$, $t\in[0,\,2\pi]$. Es la \textbf{astroide}: la curva que describe un punto de una circunferencia de radio $\tfrac14$ que rueda por dentro de la circunferencia de radio 1. Su ecuación implícita es $x^{2/3}+y^{2/3}=1$ y tiene cuatro picos, uno en cada eje.",
                  r"\pi/4",
                  r"Calcula la longitud del arco de la astroide del primer cuadrante, $t\in[0,\,\pi/2]$ (en ese intervalo $\sin(t)\ge0$ y $\cos(t)\ge0$). Por simetría, ¿cuánto mide la astroide completa?",
                  r"con $t_1=0$ y $t_2=\pi/2$: comprueba que solo se resalta el arco del primer cuadrante; después prueba con $t_2=2\pi$.")


def p_cardioide(n):
    return _plana(n, 'C', 'Una curva parametrizada en el plano: la cardioide',
                  r"Sea $\alpha(t)=(2\cos(t)-\cos(2t),\ 2\sin(t)-\sin(2t))$, $t\in[0,\,2\pi]$. Es la \textbf{cardioide}: la curva con forma de corazón que describe un punto de una circunferencia de radio 1 que rueda sin deslizar alrededor de otra circunferencia de radio 1.",
                  r"\pi/2",
                  r"Calcula la longitud de la cardioide, $t\in[0,\,2\pi]$. Comprueba primero que $\|\alpha^\prime(t)\|^2=8-8\cos(t)=16\sin^2(t/2)$.",
                  r"con $t_1=0$ y $t_2=2\pi$ (el tramo se resalta en amarillo).")


TABLA_FRENET = r"""\begin{center}
\begin{tabularx}{\linewidth}{|l|X|X|}
\hline\rowcolor{xtealsoft}
 & \textbf{Tu cálculo} & \textbf{GeoLab XR}\\\hline
\vecT, \ \vecN, \ \vecB & & \\[10pt]\hline
$\kappa$ \ y \ $\tau$ & & \\[4pt]\hline
Plano osculador & & \\[4pt]\hline
Plano normal & & \\[4pt]\hline
Plano rectificante & & \\[4pt]\hline
\end{tabularx}
\end{center}
"""


def _frenet(n, letra, titulo, intro, t0, recorre, longitud):
    c = M[letra]['espacio']
    return act(n, titulo, rf"""
{intro}

\papel\ \textbf{{(a)}} Para $t_0={t0}$, calcula $\alpha^\prime(t_0)$, $\alpha^{{\prime\prime}}(t_0)$ y $\alpha^{{\prime\prime\prime}}(t_0)$ y, con ellos, $\mathbf T(t_0)$, $\mathbf N(t_0)$, $\mathbf B(t_0)$, la curvatura $\kappa(t_0)$ y la torsión $\tau(t_0)$.
\respuesta[2.8cm]
\papel\ \textbf{{(b)}} Escribe las ecuaciones de los planos osculador, normal y rectificante en $\alpha(t_0)$.
""" + TABLA_FRENET + gafas(c['link'], codigo=letra + '7', texto=rf"\menu{{Curvas}} $\to$ \menu{{Parametrizadas}} $\to$ \menu{{En el espacio}}. Escribe $x(t)$, $y(t)$, $z(t)$ y el intervalo de $t$. Abre \menu{{Triedro de Frenet, κ y τ}}, lleva el punto a $t={t0}$ y, en \menu{{Rectas y planos del triedro}}, activa los tres planos.") + rf"""
\textbf{{(c)}} {recorre}
\respuesta[1.4cm]
\papel\ \textbf{{(d)}} {longitud} Compruébala con \menu{{Longitud de la curva}}.
\respuesta[1.4cm]""")


def p_helice(n):
    return _frenet(n, 'A', 'Triedro de Frenet y sus planos: una hélice',
                   r"Sea $\alpha(t)=\left(2\cos(t),\ 2\sin(t),\ \tfrac t2\right)$, $t\in[0,\,4\pi]$: una \textbf{hélice circular} de radio 2 (dos vueltas).",
                   r"\pi/2", r"¿Cambian $\kappa$ y $\tau$ al recorrer la curva? ¿Hacia dónde apunta siempre \vecN?",
                   r"Calcula la longitud de una vuelta de la hélice, $t\in[0,\,2\pi]$.")


def p_helice_general(n):
    return _frenet(n, 'B', 'Triedro de Frenet y sus planos: una hélice generalizada',
                   r"Sea $\alpha(t)=\left(t,\ t^2,\ \tfrac23\,t^3\right)$, $t\in[-1{,}5;\ 1{,}5]$.",
                   "1", r"Recorre la curva. ¿Son constantes $\kappa$ y $\tau$? ¿Qué relación observas entre ellas? (Las curvas con $\tau/\kappa$ constante se llaman \emph{hélices generalizadas}.)",
                   r"Calcula la longitud del tramo $t\in[0,\,1]$.")


def p_helice_C(n):
    return _frenet(n, 'C', 'Triedro de Frenet y sus planos: una hélice',
                   r"Sea $\alpha(t)=(3\cos(t),\ 3\sin(t),\ 4t)$, $t\in[0,\,4\pi]$: una \textbf{hélice circular} de radio 3 (dos vueltas).",
                   "0", r"¿Cambian $\kappa$ y $\tau$ al recorrer la curva? ¿Cómo gira el plano osculador?",
                   r"Calcula la longitud de una vuelta de la hélice, $t\in[0,\,2\pi]$.")


def _param(n, letra, titulo, intro, punto, coord, area, sing):
    c = M[letra]['param']
    return act(n, titulo, rf"""
{intro}

\papel\ \textbf{{(a)}} Comprueba que {punto} está en la superficie y halla $(u_0,v_0)$ tales que $\varphi(u_0,v_0)=P$.
\respuesta[1.2cm]
\papel\ \textbf{{(b)}} Calcula $\varphi_u(u,v)$, $\varphi_v(u,v)$ y $(\varphi_u\times\varphi_v)(u_0,v_0)$, y con ellos el plano tangente y la recta normal en $P$.
\respuesta[2.4cm]
""" + gafas(c['link'], codigo=letra + '8', texto=r"\menu{Superficies} $\to$ \menu{Parametrizadas} $\to$ \menu{General}. Escribe $\varphi(u,v)$ y los intervalos. Abre \menu{Plano tangente}, sitúa el punto y marca \menu{Curvas coordenadas} y \menu{Recta normal por P}. La curva $v=v_0$ sale en naranja y $u=u_0$ en rosa.") + rf"""
\textbf{{(c)}} {coord} ¿Por qué $\varphi_u$ y $\varphi_v$ son tangentes a ellas?
\respuesta[1.1cm]
\papel\ \textbf{{(d)}} {area}
\respuesta[1.2cm]
\textbf{{(e)}} {sing}
\respuesta[1.2cm]""")


AREA = r"Calcula el elemento de área $\|(\varphi_u\times\varphi_v)(u,v)\|$ y, con él, el área de la superficie."


def p_esfera(n):
    return _param(n, 'A', 'Una superficie parametrizada: la esfera',
                  r"Sea la esfera de centro el origen y radio 2, parametrizada por \[\varphi(u,v)=(2\sin(u)\cos(v),\ 2\sin(u)\sin(v),\ 2\cos(u)),\qquad u\in[0,\pi],\ v\in[0,2\pi],\] y sea $P=\left(\tfrac{\sqrt6}2,\ \tfrac{\sqrt6}2,\ 1\right)$.",
                  r"$P$",
                  r"¿Qué curvas de la esfera son $u=u_0$ y $v=v_0$? (piensa en la Tierra)",
                  r"Calcula el elemento de área $\|(\varphi_u\times\varphi_v)(u,v)\|$ y, con él, el área de la esfera.",
                  r"Lleva $u_0$ a $0$ (el polo norte) y calcula ahí $\varphi_u\times\varphi_v$. ¿Qué indica GeoLab XR? Es un problema de la parametrización, no de la esfera: la esfera sí tiene plano tangente en el polo, $z=2$. ¿Por qué?")


def p_cilindro(n):
    return _param(n, 'B', 'Una superficie parametrizada: el cilindro',
                  r"Sea el cilindro de radio 1 y eje $z$, parametrizado por \[\varphi(u,v)=(\cos(u),\ \sin(u),\ v),\qquad u\in[0,2\pi],\ v\in[0,3],\] y sea $P=\left(\tfrac{\sqrt2}2,\ \tfrac{\sqrt2}2,\ 1\right)$.",
                  r"$P$",
                  r"¿Qué curvas del cilindro son $u=u_0$ y $v=v_0$?",
                  AREA,
                  r"¿Hay algún punto donde $(\varphi_u\times\varphi_v)(u,v)$ se anule? ¿Qué relación hay entre la recta normal y el eje del cilindro?")


def p_cono(n):
    return _param(n, 'C', 'Una superficie parametrizada: el cono',
                  r"Sea el cono parametrizado por \[\varphi(u,v)=(v\cos(u),\ v\sin(u),\ v),\qquad u\in[0,2\pi],\ v\in[0,2],\] y sea $P=(1,0,1)$.",
                  r"$P$",
                  r"¿Qué curvas del cono son $u=u_0$ y $v=v_0$?",
                  AREA,
                  r"¿Qué ocurre con $(\varphi_u\times\varphi_v)(u,v)$ en el vértice ($v=0$)? ¿Tiene ahí la superficie plano tangente?")


def sistema(*filas):
    """Curva dada por dos ecuaciones implícitas, con llave."""
    return r"\left\{\begin{aligned}" + r"\\".join('&' + f for f in filas) + r"\end{aligned}\right."


def _traslacion(n, letra, curva_a, curva_b, param, punto):
    c = M[letra]['tras']
    return act(n, 'Una superficie de traslación', rf"""
Determina la superficie de traslación que se obtiene al deslizar {curva_a[0]}
\[{curva_a[1]}\qquad\text{{a lo largo de {curva_b[0]}}}\qquad {curva_b[1]}\]
{param}

\papel\ \textbf{{(a)}} Calcula su punto de corte $P_0$, la parametrización $\varphi(u,v)=\alpha(u)+\beta(v)-P_0$ y una ecuación implícita de la superficie. ¿Qué superficie es?
\respuesta[2.6cm]
\papel\ \textbf{{(b)}} Calcula $\varphi_u(u,v)$, $\varphi_v(u,v)$, $(\varphi_u\times\varphi_v)(u,v)$ y el plano tangente en el punto $\varphi{punto}$.
\respuesta[2cm]
""" + gafas(c['link'], codigo=letra + '9', texto=r"\menu{Superficies} $\to$ \menu{Parametrizadas} $\to$ \menu{Traslación}. Escribe $\alpha$ y $\beta$. Abre \menu{Construcción} y pulsa \menu{▶ Generar la superficie}: verás cómo se desplaza una curva a lo largo de la otra, y GeoLab XR muestra $P_0$ y $\varphi(u,v)$. Abre \menu{Plano tangente} para comprobar (b).") + r"""
\textbf{(c)} ¿Por qué se llama superficie \emph{de traslación}? Explícalo con lo que has visto en la construcción.
\respuesta[1.2cm]""")


def p_traslacion(n):
    return _traslacion(n, 'A', ('la parábola', sistema('z=-y^2,', 'x=0,')), ('la parábola', sistema('z=x^2,', 'y=0.')),
                       r"Parametrizamos las dos parábolas como $\alpha(u)=(0,\ u,\ -u^2)$ y $\beta(v)=(v,\ 0,\ v^2)$, con $u,v\in[-1{,}5;\ 1{,}5]$.", '(1,1)')


def p_traslacion_B(n):
    return _traslacion(n, 'B', ('la parábola', sistema('z=x^2,', 'y=0,')), ('la recta (el eje $y$)', sistema('x=0,', 'z=0.')),
                       r"Las parametrizamos como $\alpha(u)=(u,\ 0,\ u^2)$ y $\beta(v)=(0,\ v,\ 0)$, con $u,v\in[-1{,}5;\ 1{,}5]$.", '(1,1)')


def p_traslacion_C(n):
    return _traslacion(n, 'C', ('la semicircunferencia', sistema('y^2+z^2=4,\\ z\\ge0,', 'x=0,')), ('la recta', sistema('y=2,', 'z=0.')),
                       r"Las parametrizamos como $\alpha(u)=(0,\ 2\cos(u),\ 2\sin(u))$, $u\in[0,\pi]$, y $\beta(v)=(v,\ 2,\ 0)$, $v\in[0,5]$.", r'\left(\tfrac\pi2,\ 1\right)')


def _revolucion(n, letra, titulo, intro, pregunta, uv):
    c = M[letra]['rev']
    return act(n, titulo, rf"""
{intro}

\papel\ \textbf{{(a)}} Escribe la parametrización $\varphi(u,v)$ de la superficie de revolución, con $v\in[0,2\pi]$ el ángulo de giro, y una ecuación implícita de la superficie.
\respuesta[2cm]
\papel\ \textbf{{(b)}} Calcula $\varphi_u(u,v)$, $\varphi_v(u,v)$, $(\varphi_u\times\varphi_v)(u,v)$ y el plano tangente en el punto $\varphi{uv}$.
\respuesta[2.2cm]
""" + gafas(c['link'], codigo=letra + '10', texto=r"\menu{Superficies} $\to$ \menu{Parametrizadas} $\to$ \menu{Revolución}. Escribe $x(u)$ y $z(u)$ de la curva que gira y el intervalo de $u$. Abre \menu{Construcción} y pulsa \menu{▶ Generar la superficie} para verla girar. Abre \menu{Plano tangente} para comprobar (b).") + rf"""
\textbf{{(c)}} {pregunta}
\respuesta[1.4cm]""")


def p_toro(n):
    return _revolucion(n, 'A', 'Una superficie de revolución: el toro',
                       r"Consideramos la circunferencia" + "\n" + r"\[" + sistema('(x-2)^2+z^2=1,', 'y=0,') + r"\]" + "\n" +
                       r"que está en el plano $XZ$, y la giramos alrededor del eje $z$. La parametrizamos como $\alpha(u)=(2+\cos(u),\ 0,\ \sin(u))$, $u\in[0,2\pi]$.",
                       r"¿En qué puntos es vertical la normal? ¿Cómo es allí el plano tangente?",
                       r"\left(\tfrac\pi2,\ \tfrac\pi4\right)")


def p_paraboloide(n):
    return _revolucion(n, 'B', 'Una superficie de revolución: el paraboloide',
                       r"Consideramos la parábola" + "\n" + r"\[" + sistema('z=x^2,', 'y=0,') + r"\qquad x\in[0,\ 3/2],\]" + "\n" +
                       r"que está en el plano $XZ$, y la giramos alrededor del eje $z$. La parametrizamos como $\alpha(u)=(u,\ 0,\ u^2)$, $u\in[0,\ 3/2]$.",
                       r"¿Qué ocurre con $(\varphi_u\times\varphi_v)(u,v)$ en el vértice ($u=0$)? ¿Tiene la superficie un pico ahí, o es un problema de la parametrización?",
                       r"(1,0)")


def p_catenoide(n):
    return _revolucion(n, 'C', 'Una superficie de revolución: el catenoide',
                       r"Consideramos la catenaria" + "\n" + r"\[" + sistema(r'x=\cosh(z),', 'y=0,') + r"\qquad z\in[-1{,}2;\ 1{,}2],\]" + "\n" +
                       r"que está en el plano $XZ$, y la giramos alrededor del eje $z$. La parametrizamos como $\alpha(u)=(\cosh(u),\ 0,\ u)$, $u\in[-1{,}2;\ 1{,}2]$.",
                       r"¿Cuál es la circunferencia más pequeña de la superficie (la ``\textit{cintura}'')? ¿Cómo es el plano tangente en sus puntos?",
                       r"(0,0)")


def p_hiperboloide(n):
    c = M['A']['reg']
    return act(n, 'Una superficie reglada: el hiperboloide de una hoja', r"""
Halla una parametrización de la superficie reglada cuya directriz es la circunferencia
\[""" + sistema('x^2+y^2=1,', 'z=0,') + r"""\]
y cuya generatriz por el punto $(\cos(u),\ \sin(u),\ 0)$ tiene la dirección $g(u)=(-\sin(u),\ \cos(u),\ 1)$. Parametrizamos la directriz como $\alpha(u)=(\cos(u),\ \sin(u),\ 0)$, $u\in[0,2\pi]$, y tomamos $v\in[-1{,}5;\ 1{,}5]$.

\papel\ \textbf{(a)} Escribe $\varphi(u,v)=\alpha(u)+v\,g(u)$ y comprueba que sus puntos cumplen $x^2+y^2-z^2=1$.
\respuesta[2cm]
\papel\ \textbf{(b)} Repite el apartado (a) con la dirección $\tilde g(u)=(\sin(u),\ -\cos(u),\ 1)$: escribe $\psi(u,v)=\alpha(u)+v\,\tilde g(u)$ y comprueba que es la misma superficie. Hay, por tanto, \textbf{dos sistemas de generatrices}.
\respuesta[2cm]
""" + gafas(c['link'], codigo='A11', texto=r"\menu{Superficies} $\to$ \menu{Parametrizadas} $\to$ \menu{Regladas}. Escribe $\alpha$ y $g$, abre \menu{Construcción} y pulsa \menu{▶ Generar la superficie}. Después cambia $g$ por $\tilde g$ y vuelve a generarla: ¿sale la misma superficie? Abre \menu{Plano tangente} para comprobar (c).") + r"""
\papel\ \textbf{(c)} Halla las dos generatrices (una de cada sistema) que pasan por el punto $(1,0,0)$. Calcula $\varphi_u(u,v)$, $\varphi_v(u,v)$ y $\varphi_u\times\varphi_v$ en ese punto, y comprueba que las dos generatrices están contenidas en el plano tangente.
\respuesta[2cm]""")


def p_helicoide(n):
    c = M['B']['reg']
    return act(n, 'Una superficie reglada: el helicoide', r"""
Halla una parametrización de la superficie reglada cuya directriz es el eje $z$,
\[""" + sistema('x=0,', 'y=0,') + r"""\]
y cuyas generatrices son horizontales: la que pasa por el punto $(0,0,u)$ tiene la dirección $g(u)=(\cos(u),\ \sin(u),\ 0)$. Parametrizamos la directriz como $\alpha(u)=(0,\ 0,\ u)$, $u\in[0,2\pi]$, y tomamos $v\in[-1,1]$.

\papel\ \textbf{(a)} Escribe $\varphi(u,v)=\alpha(u)+v\,g(u)$ y comprueba que sus puntos cumplen $y\cos(z)=x\sin(z)$.
\respuesta[2.2cm]
\papel\ \textbf{(b)} ¿Qué generatriz pasa por el punto $\left(\tfrac12,0,0\right)$? Calcula $\varphi_u(u,v)$, $\varphi_v(u,v)$ y $\varphi_u\times\varphi_v$ en ese punto. ¿Está la generatriz contenida en el plano tangente?
\respuesta[2.2cm]
""" + gafas(c['link'], codigo='B11', texto=r"\menu{Superficies} $\to$ \menu{Parametrizadas} $\to$ \menu{Regladas}. Escribe $\alpha$ y $g$. Abre \menu{Construcción} y pulsa \menu{▶ Generar la superficie}: verás la superficie formada por rectas. Con \menu{Plano tangente} y \menu{Curvas coordenadas} comprueba (b): la generatriz es la curva $u=u_0$.") + r"""
\textbf{(c)} Esta superficie se llama \emph{helicoide}. ¿Dónde la has visto en arquitectura?
\respuesta[1.2cm]""")


def p_silla_reglada(n):
    c = M['C']['reg']
    return act(n, 'Una superficie reglada: el paraboloide hiperbólico', r"""
Halla una parametrización de la superficie reglada cuya directriz es la recta
\[""" + sistema('y=x,', 'z=0,') + r"""\]
y cuya generatriz por el punto $(u,\ u,\ 0)$ tiene la dirección $g(u)=(1,\ -1,\ 4u)$. Parametrizamos la directriz como $\alpha(u)=(u,\ u,\ 0)$, $u\in[-1,1]$, y tomamos $v\in[-1,1]$.

\papel\ \textbf{(a)} Escribe $\varphi(u,v)=\alpha(u)+v\,g(u)$ y comprueba que sus puntos cumplen $z=x^2-y^2$.
\respuesta[2cm]
\papel\ \textbf{(b)} ¿Qué generatriz pasa por el origen? Calcula $\varphi_u(u,v)$, $\varphi_v(u,v)$ y $\varphi_u\times\varphi_v$ en ese punto. ¿Está la generatriz contenida en el plano tangente?
\respuesta[2cm]
""" + gafas(c['link'], codigo='C11', texto=r"\menu{Superficies} $\to$ \menu{Parametrizadas} $\to$ \menu{Regladas}. Escribe $\alpha$ y $g$. Abre \menu{Construcción} y pulsa \menu{▶ Generar la superficie}: verás la superficie formada por rectas. Con \menu{Plano tangente} y \menu{Curvas coordenadas} comprueba (b).") + r"""
\papel\ \textbf{(c)} Por cada punto de esta superficie pasan \emph{dos} rectas contenidas en ella. Construye el otro sistema de generatrices: con la directriz $\beta(u)=(u,\ -u,\ 0)$ y la dirección $\tilde g(u)=(1,\ 1,\ 4u)$, escribe $\psi(u,v)=\beta(u)+v\,\tilde g(u)$, comprueba que es la misma superficie y halla la otra generatriz que pasa por el origen.
\respuesta[2cm]""")


ACTIVIDADES_PARAM = {
 'A': [p_cicloide, p_helice, p_esfera, p_traslacion, p_toro, p_hiperboloide],
 'B': [p_astroide, p_helice_general, p_cilindro, p_traslacion_B, p_paraboloide, p_helicoide],
 'C': [p_cardioide, p_helice_C, p_cono, p_traslacion_C, p_catenoide, p_silla_reglada],
}

RECORDATORIO_PLANO = r"\begin{nota}\small\textbf{Recordatorio: curvas en el plano $\mathbb{R}^2$.} Sea $\alpha(t)=(x(t),\,y(t))$, $t\in I$, una curva en el plano $\mathbb{R}^2$ y $t_0\in I$ con $\alpha^\prime(t_0)=(x^\prime(t_0),\,y^\prime(t_0))\neq(0,0)$. La \textbf{recta tangente} en $\alpha(t_0)$ es $(x,y)=\alpha(t_0)+\lambda\,\alpha^\prime(t_0)$ ($\lambda\in\mathbb{R}$) y el \textbf{vector tangente} es $\alpha^\prime(t_0)/\|\alpha^\prime(t_0)\|$. La \textbf{recta normal} es la recta que pasa por $\alpha(t_0)=(x_0,y_0)$ y es perpendicular a $\alpha^\prime(t_0)$: si $\alpha^\prime(t_0)=(a,b)$, su vector director es $(-b,\,a)$ y su ecuación es $a\,(x-x_0)+b\,(y-y_0)=0$.\end{nota}"

# --------------------------------------------------------------------------- cuadernos por temas
# Cada entrada: (actividad, modelo del que se toma el ejemplo, título). Se reutilizan los mismos
# ejemplos y los mismos códigos QR de los modelos A, B y C.
CUADERNOS = {
 'implicitas': dict(
  titulo='Curvas y superficies implícitas', cabecera='Implícitas', portada='implícitas',
  presentacion=r"""En este cuaderno trabajarás con curvas y superficies dadas por una \textbf{ecuación implícita}, $f(x,y)=0$ o $F(x,y,z)=0$: cónicas, curvas planas, cuádricas y curvas del espacio que son intersección de dos superficies. La herramienta principal es el \textbf{gradiente}, que es perpendicular a la curva o a la superficie.""",
  acts=[
   (a_cono, 'A', None),
   (a_icurve, 'A', None),
   (a_icurve, 'C', None),
   (a_cuadrica, 'A', None),
   (a_cuadrica, 'B', None),
   (a_cuadrica, 'C', None),
   (a_tangente, 'A', r'Plano tangente y recta normal: un elipsoide'),
   (a_tangente, 'B', r'Plano tangente y recta normal: un paraboloide'),
   (a_inter, 'A', r'Curva intersección de una esfera y un cilindro'),
   (a_inter, 'C', r'Curva intersección de dos cilindros perpendiculares'),
  ]),
 'parametricas': dict(
  titulo='Curvas y superficies parametrizadas', cabecera='Parametrizadas', portada='parametrizadas',
  # menos espacio por respuesta, para que cada actividad (con su parte de explorar) quepa en un folio
  preambulo=r"\renewcommand{\respuesta}[1][2.2cm]{\par\noindent\rule{0pt}{\dimexpr #1*15/10\relax}\par}",
  presentacion=r"""En este cuaderno trabajarás con curvas y superficies dadas por una \textbf{parametrización}, $\alpha(t)$ o $\varphi(u,v)$: curvas planas y del espacio, superficies generales y superficies de traslación, de revolución y regladas. Las herramientas principales son las \textbf{derivadas}: el vector tangente $\alpha^\prime$, el triedro de Frenet y los vectores $\varphi_u$, $\varphi_v$ y $\varphi_u\times\varphi_v$. Cada actividad acaba con \textbf{Explora con las gafas}: haz la figura grande, métete dentro y recórrela con las manos.""",
  acts=[
   (p_cicloide, None, None, RECORDATORIO_PLANO, 
    r"Mueve el punto despacio hasta llevarlo a $t=2\pi$. Fíjate en la recta tangente al acercarte al suelo: ¿qué le pasa justo en el pico? Ahora gira la figura con la mano y mírala de canto."),
   (p_astroide, None, None, RECORDATORIO_PLANO, 
    r"Recorre la astroide con el punto y para en cada uno de los cuatro picos. Señala con el dedo en el aire la dirección de la recta tangente justo antes y justo después del pico: ¿coinciden?"),
   (p_helice, None, None, 
    r"Agranda la hélice con \menu{Tamaño en la habitación} hasta que te llegue a la altura de la cabeza y pulsa \menu{▶ Recorrer la curva}. Sigue el punto con la mano: ¿hacia dónde señala siempre \vecN? Mete la cabeza en el centro de la hélice y mira hacia arriba."),
   (p_helice_general, None, None, 
    r"Pulsa \menu{▶ Recorrer la curva} y sigue el plano osculador con la palma de la mano, como si la curva se apoyara en ella. ¿En qué parte de la curva gira más deprisa la mano?"),
   (p_esfera, None, None, 
    r"Sube \menu{Tamaño en la habitación} al máximo y acércate hasta meter la cabeza dentro de la esfera. Desde dentro, mira hacia arriba: ¿cómo se ven los meridianos y los paralelos al llegar al polo?"),
   (p_cono, None, None, 
    r"Agranda el cono y pon un ojo justo en el vértice: ¿cómo ves las generatrices desde ahí? Recorre después con el dedo una generatriz y una circunferencia $v=v_0$."),
   (p_traslacion, None, None, 
    r"Pulsa \menu{▶ Generar la superficie} y páralo con \menu{Pausar} a la mitad. Avanza de 5 en 5 con \menu{Parte generada +} y deja las \menu{Curvas generadoras} visibles. Después agranda la silla al máximo, colócate debajo y mira hacia arriba: ¿en qué dirección se curva hacia arriba y en cuál hacia abajo?"),
   (p_toro, None, None, 
    r"Pulsa \menu{▶ Generar la superficie} y mira cómo gira la circunferencia. Luego sube \menu{Tamaño en la habitación} al máximo y mete la cabeza dentro del tubo del toro: ¿qué forma tiene lo que ves a tu alrededor? Sal por el agujero del centro."),
   (p_catenoide, None, None, 
    r"Genera la superficie con \menu{▶ Generar la superficie}. Agrándala y métete dentro por arriba, como en una chimenea: baja hasta la cintura y vuelve a subir. ¿Dónde notas que la superficie está más cerca de ti?"),
   (p_hiperboloide, None, None, 
    r"Pulsa \menu{▶ Generar la superficie} y cuenta cómo aparecen las rectas una a una. Agranda la figura, métete dentro y ponte a la altura de la cintura: mira hacia arriba y busca las rectas. Así se construyen las torres de refrigeración."),
   (p_helicoide, None, None, 
    r"Genera la superficie con \menu{▶ Generar la superficie}. Agrándala hasta tu altura, colócate junto al eje y recorre el helicoide con la mano como si subieras una escalera de caracol: ¿qué recta tienes siempre debajo de la mano?"),
  ]),
}


def cuaderno(clave):
    c = CUADERNOS[clave]
    out = [r"""\documentclass[11pt]{article}
\makeatletter\def\input@path{{../}}\makeatother   % xredu.sty está en la carpeta taller
\usepackage{xredu}
\cabecera{Curvas y superficies """ + c['portada'] + r""" en realidad mixta}
""" + c.get('preambulo', '') + r"""
\begin{document}
\portadabase[""" + c['portada'] + r"""]{Cuaderno de actividades}
\cajagrupo
""", INTRO + '\n' + c['presentacion'] + '\n', ORGANIZACION, GUIA, "\\newpage\n\\section*{Actividades}\n"]
    for k, (f, letra, titulo, *extra) in enumerate(c['acts'], 1):
        t = f(k) if letra is None else f(k, letra)
        recordatorio = extra[0] if len(extra) == 2 else None
        explora = extra[-1] if extra else None
        if explora:
            i = t.rindex('\\end{tarea}')
            t = t[:i] + '\\explora ' + explora + '\n\\respuesta[1.4cm]\n' + t[i:]
        if recordatorio:
            i = t.index('\n', t.index('\\begin{tarea}')) + 1
            t = t[:i] + recordatorio + '\n' + t[i:]
        if titulo:
            i = t.index('{Actividad'); j = t.index('}\n', i)
            t = t[:i] + '{Actividad ' + str(k) + '. ' + titulo + t[j:]
        out.append(t)
    out.append(CIERRE)
    return '\n'.join(out)


if __name__ == '__main__':
    for L in 'ABC':
        with open(AQUI / 'completo' / f'modelo_{L}.tex', 'w', encoding='utf-8') as fh:
            fh.write(modelo(L))
        print('completo/modelo_' + L + '.tex')
    for clave in CUADERNOS:
        with open(AQUI / clave / f'cuaderno_{clave}.tex', 'w', encoding='utf-8') as fh:
            fh.write(cuaderno(clave))
        print(f'{clave}/cuaderno_{clave}.tex')
    import json
    with open(AQUI / '../docs/actividades.mjs', 'w', encoding='utf-8') as fh:
        fh.write('// Generado por taller/generar_modelos.py: enlaces cortos ?act=… de las actividades de los cuadernos\n')
        fh.write('export const ACTIVIDADES=' + json.dumps(ACTS, ensure_ascii=False, indent=1) + ';\n')
    print('../docs/actividades.mjs', len(ACTS))
