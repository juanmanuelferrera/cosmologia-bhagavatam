#!/usr/bin/env python3
"""Build organized Spanish compendium: 'Argumentos terraplanistas y cosmología védica'."""

from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent
DIAG = ROOT / "diagrams"
ASSETS = ROOT / "assets"
FONTS = ASSETS / "fonts"
HTML_OUT = ROOT / "terraplanismo_es.html"
PDF_OUT = ROOT / "Argumentos-Terraplanistas-y-Cosmologia-Vedica.pdf"


def load_svg(name: str) -> str:
    svg = (DIAG / name).read_text(encoding="utf-8").strip()
    svg = re.sub(r'\s+width="[^"]+"', "", svg, count=1)
    svg = re.sub(r'\s+height="[^"]+"', "", svg, count=1)
    return svg


def img_uri(name: str) -> str:
    return (ASSETS / name).resolve().as_uri()


def font_uri(name: str) -> str:
    return (FONTS / name).resolve().as_uri()


def build_css() -> str:
    return f"""
@font-face {{
  font-family: 'EB Garamond';
  src: url('{font_uri("EBGaramond-Regular.otf")}') format('opentype');
  font-weight: 400;
  font-style: normal;
}}
@font-face {{
  font-family: 'EB Garamond';
  src: url('{font_uri("EBGaramond-Italic.otf")}') format('opentype');
  font-weight: 400;
  font-style: italic;
}}
@font-face {{
  font-family: 'EB Garamond';
  src: url('{font_uri("EBGaramond-Medium.otf")}') format('opentype');
  font-weight: 500;
  font-style: normal;
}}
@font-face {{
  font-family: 'EB Garamond';
  src: url('{font_uri("EBGaramond-MediumItalic.otf")}') format('opentype');
  font-weight: 500;
  font-style: italic;
}}
@font-face {{
  font-family: 'EB Garamond';
  src: url('{font_uri("EBGaramond-SemiBold.otf")}') format('opentype');
  font-weight: 600;
  font-style: normal;
}}
@font-face {{
  font-family: 'EB Garamond';
  src: url('{font_uri("EBGaramond-SemiBoldItalic.otf")}') format('opentype');
  font-weight: 600;
  font-style: italic;
}}

@page {{
  size: 160mm 230mm;
  margin: 16.5mm 15.5mm 16.5mm 15.5mm;
  background: #FFFFFF;
  @top-right {{
    content: "Argumentos terraplanistas y cosmología védica";
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 7.4pt;
    font-style: italic;
    color: #82776C;
    border-bottom: 0.35pt solid #D9C08A;
    padding-bottom: 1.4mm;
    margin-bottom: 3mm;
    vertical-align: bottom;
    width: 100%;
  }}
  @bottom-center {{
    content: counter(page);
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 8.3pt;
    color: #5E5650;
  }}
}}

@page :first {{
  margin: 14mm 15.5mm 16mm 15.5mm;
  @top-right {{ content: none; border: none; }}
}}

* {{
  box-sizing: border-box;
}}

html, body {{
  margin: 0;
  padding: 0;
  background: #FFFFFF;
  color: #1E1A17;
  font-family: 'EB Garamond', Georgia, serif;
  font-size: 9.75pt;
  line-height: 1.4;
  hyphens: auto;
  -webkit-font-smoothing: antialiased;
}}

/* Title Banner */
.title-banner {{
  background: #FAF6EE;
  border-top: 1.3pt solid #A8823A;
  border-bottom: 0.9pt solid #A8823A;
  padding: 6mm 6mm 5.2mm 6mm;
  text-align: center;
  margin-bottom: 5.5mm;
}}

.banner-medallion {{
  width: 24mm;
  height: 24mm;
  border-radius: 50%;
  overflow: hidden;
  border: 0.8pt solid #A8823A;
  margin: 0 auto 3.2mm auto;
  background: #FFFFFF;
}}
.banner-medallion img {{
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}}

.banner-kicker {{
  font-size: 7.4pt;
  font-weight: 600;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: #6E2C10;
  margin-bottom: 1.6mm;
}}

.banner-title {{
  font-size: 19pt;
  font-weight: 600;
  line-height: 1.13;
  color: #1E1A17;
  margin: 0 0 1.4mm 0;
  hyphens: none;
}}

.banner-subtitle {{
  font-size: 10.6pt;
  font-style: italic;
  color: #5E5650;
  margin: 0 0 3mm 0;
}}

.banner-intro {{
  font-size: 9.3pt;
  line-height: 1.36;
  color: #2B2520;
  margin: 0 auto;
  max-width: 116mm;
}}

/* Compact TOC */
.toc-box {{
  background: #FAF6EE;
  border: 0.5pt solid #D9C08A;
  border-radius: 1.5mm;
  padding: 3.4mm 4.4mm 3mm 4.4mm;
  margin-bottom: 5.5mm;
  break-inside: avoid;
}}
.toc-box + .part-header {{
  break-before: page;
  page-break-before: always;
}}
.toc-heading {{
  font-size: 7.6pt;
  font-weight: 600;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: #6E2C10;
  border-bottom: 0.4pt solid #D9C08A;
  padding-bottom: 1.2mm;
  margin: 0 0 2.2mm 0;
}}
.toc-grid {{
  width: 100%;
  border-collapse: collapse;
  font-size: 8.45pt;
  line-height: 1.3;
  hyphens: none;
}}
.toc-grid td {{
  vertical-align: top;
  padding: 0.9mm 2.2mm 0.9mm 0;
  width: 50%;
}}
.toc-part {{
  font-weight: 600;
  color: #6E2C10;
  display: block;
  margin-bottom: 0.5mm;
}}
.toc-items {{
  color: #3A322C;
  font-size: 8.05pt;
}}

/* Part Divider */
.part-header {{
  margin: 5.5mm 0 3.2mm 0;
  padding: 2mm 3.5mm;
  background: #FAF6EE;
  border-left: 2.5pt solid #6E2C10;
  border-bottom: 0.5pt solid #D9C08A;
  break-inside: avoid;
  page-break-inside: avoid;
  break-after: avoid;
  page-break-after: avoid;
}}
.part-kicker {{
  font-size: 7pt;
  font-weight: 600;
  letter-spacing: 0.13em;
  text-transform: uppercase;
  color: #A8823A;
  display: block;
  margin-bottom: 0.3mm;
}}
.part-title {{
  font-size: 12.2pt;
  font-weight: 600;
  color: #6E2C10;
  margin: 0;
  hyphens: none;
}}

/* Entry Block */
.arg-block {{
  margin: 0 0 4.5mm 0;
  padding-bottom: 3.1mm;
  border-bottom: 0.35pt solid #E3D6BC;
  break-inside: auto;
}}

.arg-header {{
  display: flex;
  align-items: baseline;
  gap: 2.4mm;
  margin: 0 0 1.6mm 0;
  break-inside: avoid;
  page-break-inside: avoid;
  break-after: avoid;
  page-break-after: avoid;
}}

.arg-num {{
  font-size: 8.2pt;
  font-weight: 600;
  color: #FFFFFF;
  background: #6E2C10;
  border-radius: 1mm;
  padding: 0.45mm 1.7mm;
  letter-spacing: 0.04em;
  flex-shrink: 0;
  line-height: 1.2;
}}

.arg-title {{
  font-size: 10.6pt;
  font-weight: 600;
  color: #1E1A17;
  line-height: 1.22;
  margin: 0;
  hyphens: none;
}}

.field-label {{
  font-size: 7.2pt;
  font-weight: 600;
  letter-spacing: 0.09em;
  text-transform: uppercase;
  color: #3B5B6D;
  margin-right: 1mm;
}}

.arg-claim {{
  background: #F4F7F9;
  border-left: 1.6pt solid #3B5B6D;
  padding: 1.6mm 3mm;
  margin: 0 0 1.9mm 0;
  font-size: 9.2pt;
  line-height: 1.35;
  color: #223039;
  break-inside: avoid;
}}

.arg-block p {{
  margin: 0 0 1.7mm 0;
  text-align: left;
  orphans: 3;
  widows: 3;
}}

.arg-block ul {{
  margin: 0.6mm 0 1.8mm 0;
  padding-left: 4.5mm;
  list-style: none;
}}

.arg-block ul > li {{
  position: relative;
  margin-bottom: 1.05mm;
  padding-left: 1.5mm;
  font-size: 9.35pt;
  line-height: 1.36;
  orphans: 2;
  widows: 2;
}}

.arg-block ul > li::before {{
  content: "•";
  position: absolute;
  left: -2.7mm;
  color: #A8823A;
  font-weight: 600;
}}

.arg-block ol {{
  margin: 0.8mm 0 1.9mm 0;
  padding-left: 5.2mm;
  font-size: 9.25pt;
  line-height: 1.36;
}}
.arg-block ol > li {{
  margin-bottom: 1.05mm;
  orphans: 2;
  widows: 2;
}}

/* Quote box */
.quote-inline {{
  background: #FAF6EE;
  border-left: 1.9pt solid #A8823A;
  padding: 1.9mm 3.3mm;
  margin: 1.9mm 0 2.1mm 0;
  font-size: 9.05pt;
  font-style: italic;
  line-height: 1.36;
  color: #2B2520;
  break-inside: avoid;
  page-break-inside: avoid;
}}
.quote-inline .orig-en {{
  display: block;
  font-style: italic;
  margin-bottom: 1.1mm;
}}
.quote-inline .trad-es {{
  display: block;
  font-style: normal;
  color: #3A322C;
  border-top: 0.3pt solid #DFD2B8;
  padding-top: 1mm;
  font-size: 8.8pt;
}}
.quote-inline .cite {{
  display: block;
  font-style: normal;
  font-size: 7.75pt;
  color: #6E2C10;
  margin-top: 0.9mm;
}}

/* Takeaway */
.takeaway {{
  background: #FBF8F2;
  border: 0.45pt solid #D9C08A;
  border-radius: 1mm;
  padding: 1.45mm 2.8mm;
  font-size: 9pt;
  line-height: 1.33;
  color: #3A2E25;
  margin: 1.7mm 0 0 0;
  break-inside: avoid;
  page-break-inside: avoid;
}}
.takeaway strong {{
  color: #6E2C10;
}}

/* Honest / method note */
.note-box {{
  background: #F7F6F2;
  border-left: 1.6pt solid #82776C;
  padding: 1.6mm 3mm;
  margin: 1.8mm 0;
  font-size: 8.75pt;
  line-height: 1.34;
  color: #3E3833;
  break-inside: avoid;
}}

/* Figures */
.svg-fig {{
  margin: 2.3mm 0 2.3mm 0;
  padding: 2mm 2.2mm 1.5mm 2.2mm;
  border: 0.4pt solid #DFD2B8;
  background: #FFFEFA;
  border-radius: 1.2mm;
  text-align: center;
  break-inside: avoid;
  page-break-inside: avoid;
}}
.svg-fig svg {{
  width: 100%;
  max-height: 68mm;
  height: auto;
  display: block;
  margin: 0 auto;
}}
.svg-fig figcaption {{
  font-size: 7.8pt;
  font-style: italic;
  color: #5E5650;
  margin-top: 1.3mm;
  line-height: 1.28;
}}
.svg-fig figcaption strong {{
  font-style: normal;
  color: #6E2C10;
}}

/* Tables */
table.mini-tbl {{
  width: 100%;
  border-collapse: collapse;
  margin: 1.6mm 0 2mm 0;
  font-size: 8.1pt;
  line-height: 1.28;
  hyphens: none;
  break-inside: avoid;
  page-break-inside: avoid;
}}
table.mini-tbl thead {{
  display: table-header-group;
}}
table.mini-tbl th {{
  background: #FAF6EE;
  color: #6E2C10;
  font-weight: 600;
  text-align: left;
  padding: 1.25mm 1.7mm;
  border-top: 0.7pt solid #A8823A;
  border-bottom: 0.6pt solid #A8823A;
}}
table.mini-tbl td {{
  padding: 1.1mm 1.7mm;
  border-bottom: 0.3pt solid #E3D6BC;
  vertical-align: top;
}}
table.mini-tbl tr {{
  break-inside: avoid;
  page-break-inside: avoid;
}}

a {{
  color: #3B5B6D;
  text-decoration: none;
}}

.footer-note {{
  margin-top: 5mm;
  padding-top: 2.6mm;
  border-top: 0.6pt solid #D9C08A;
  font-size: 7.9pt;
  line-height: 1.38;
  color: #5E5650;
  break-inside: avoid;
}}
.footer-note strong {{
  color: #6E2C10;
}}
"""


def build_html() -> str:
    fig2 = load_svg("fig2_tres_escalas.svg")
    fig4 = load_svg("fig4_himalayas_dos_escalas.svg")
    fig5 = load_svg("fig5_kala_cakra_marcos.svg")
    fig6 = load_svg("fig6_australia_akarsana.svg")
    fig7 = load_svg("fig7_torre_densidades.svg")
    fig8 = load_svg("fig8_prabhupada_acintya.svg")
    fig9 = load_svg("fig9_brujula_meru_magnetismo.svg")
    fig10 = load_svg("fig10_refutacion_sailing.svg")

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <title>Argumentos terraplanistas y cosmología védica</title>
  <style>{build_css()}</style>
</head>
<body>

<header class="title-banner">
  <div class="banner-medallion">
    <img src="{img_uri('cover.jpg')}" alt="Ilustración de Bhū-maṇḍala">
  </div>
  <div class="banner-kicker">Compendio organizado · Física, cosmografía purāṇica y citas textuales</div>
  <h1 class="banner-title">Argumentos terraplanistas<br>y cosmología védica</h1>
  <p class="banner-subtitle">26 argumentos recopilados de notas, archivos y debates, con refutaciones y citas literales de vedabase.cc</p>
  <p class="banner-intro">Este documento reúne y ordena los argumentos terraplanistas analizados en tus archivos de Kavya, notas personales, la cosmología de <em>Śrīmad-Bhāgavatam</em> y la respuesta a <em>Sailing to Jambūdvīpa</em>. Cada ficha expone el argumento, su refutación técnica o textual, las citas literales verificadas y una conclusión en una frase.</p>
</header>

<div class="toc-box">
  <div class="toc-heading">Estructura del compendio (5 partes · 26 fichas)</div>
  <table class="toc-grid">
    <tr>
      <td>
        <span class="toc-part">Parte I · Agua, gravedad y densidad (01–05)</span>
        <span class="toc-items">01 Océanos que se derraman · 02 Río Nilo · 03 Australia y <em>ākarṣaṇa-śakti</em> · 04 Mandarina y mariposas · 05 Torre de densidades.</span>
      </td>
      <td>
        <span class="toc-part">Parte IV · Cosmología del Bhāgavatam (19–23)</span>
        <span class="toc-items">19 Bhū-maṇḍala vs. <em>bhū-gola</em> · 20 Himalayas y 14 planos · 21 Ananta Śeṣa y Varāhadeva · 22 <em>Sailing to Jambūdvīpa</em> · 23 Richard Thompson (Sadāpūta dāsa).</span>
      </td>
    </tr>
    <tr>
      <td>
        <span class="toc-part">Parte II · Horizonte, óptica e ingeniería (06–12)</span>
        <span class="toc-items">06 Horizonte en avión · 07 Ajuste de cabeceo · 08 Ciudades y refracción · 09 Cámaras P900/P1000 · 10 Instrumentos · 11 Ingeniería civil · 12 Globos, Falcon 9 y amerizaje.</span>
      </td>
      <td>
        <span class="toc-part">Parte V · Śrīla Prabhupāda y método (24–26)</span>
        <span class="toc-items">24 Carta a Mādhava (1976) · 25 Crítica a la gravedad y NASA · 26 Conclusión epistémica y método vaiṣṇava.</span>
      </td>
    </tr>
    <tr>
      <td colspan="2" style="width:100%;">
        <span class="toc-part">Parte III · Mapas, vuelos, rotación y estrellas (13–18)</span>
        <span class="toc-items">13 Proyección azimutal · 14 Rutas aéreas del sur · 15 Rotación diaria y <em>Jyotiṣa</em> · 16 Dos polos celestes, Sol y eclipses · 17 Brújula, Meru y <em>Rupes Nigra</em> · 18 Diez predicciones falsadas.</span>
      </td>
    </tr>
  </table>
</div>

<!-- ==================== PARTE I ==================== -->
<div class="part-header">
  <span class="part-kicker">Parte I</span>
  <h2 class="part-title">Agua, gravedad y «solo densidad»</h2>
</div>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">01</span><h3 class="arg-title">El agua de los océanos se derramaría de una esfera</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> el agua siempre busca estar nivelada y no puede adherirse al exterior de una bola; en una Tierra esférica los océanos caerían al espacio.</div>
  <p>Este argumento confunde «nivelado» con «plano euclidiano». Un líquido en equilibrio adopta una superficie perpendicular a la fuerza que lo atrae. Como la atracción apunta radialmente hacia el centro del planeta en todos los puntos, la superficie equipotencial de equilibrio es precisamente una esfera (un geoide).</p>
  <p>En una esfera no existe un «abajo cósmico» fuera del planeta hacia el cual el agua pueda verterse. El agua se derrama de un globo terráqueo de escritorio únicamente porque la gravedad real de la Tierra la atrae hacia el suelo debajo del globo. En el marco teológico de la <em>Bhagavad-gītā</em>, Kṛṣṇa sostiene todos los planetas y sus elementos mediante Su propia energía.</p>
  <div class="quote-inline">«Yo entro en cada planeta y mediante Mi energía ellos permanecen en órbita. Yo Me convierto en la luna y de tal modo proveo el jugo vital a todos los vegetales.»<span class="cite">BG 15.13 · <a href="https://vedabase.cc/es/bg/15/13/">vedabase.cc/es/bg/15/13/</a></span></div>
  <p class="takeaway"><strong>En una frase:</strong> el agua no se derrama porque «nivelado» significa equidistante del centro de atracción, no plano en línea recta.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">02</span><h3 class="arg-title">El río Nilo fluye «hacia arriba» sobre la curvatura terrestre</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> el Nilo recorre unos 6.650 km hacia el norte; si la Tierra es una esfera, tendría que subir por la curva del planeta contra la gravedad.</div>
  <p>El error nace de equiparar «norte en un mapa de pared» con «arriba físico». Sobre una esfera, «arriba» y «abajo» no son norte y sur: «abajo» es hacia el centro de la Tierra. La gravedad actúa perpendicular al geoide en cada punto, de modo que seguir la curvatura terrestre a altitud constante equivale a estar completamente llano.</p>
  <p>Con datos topográficos verificables, el Nilo desciende de manera continua desde su salida del lago Victoria (unos <strong>1.134 m</strong> sobre el nivel del mar, en Jinja) pasando por las cataratas Murchison (~620 m), Juba (~450 m), Jartum (~380 m) y El Cairo (~23 m) hasta el mar Mediterráneo (<strong>0 m</strong>). Tampoco es cierto que la curvatura «frene el flujo un 5 % o un 20 %» (dato erróneo que circulaba en una nota antigua); lo que frena localmente un río son la fricción del cauce y los meandros, mientras el gradiente altimétrico neto permanece siempre descendente.</p>
  <p class="takeaway"><strong>En una frase:</strong> norte no es arriba; el Nilo baja sin interrupción desde 1.134 m hasta 0 m respecto al nivel del mar.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">03</span><h3 class="arg-title">Si no existe la gravedad ciega, ¿cómo no se caen en Australia?</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> si la Tierra fuera un globo y el <em>Bhāgavatam</em> niega la gravedad moderna, las personas del hemisferio sur estarían boca abajo y caerían al vacío.</div>
  <p>Mucho antes de Newton, el astrónomo indio <strong>Bhāskarācārya</strong> (<em>Siddhānta-śiromaṇi</em>, siglo XII, obra citada por Śrīla Prabhupāda en el significado de CC Antya 2.10) explicó que en una esfera suspendida en el espacio no existe un «abajo» externo al que caerse. Todo cuerpo pesado es atraído hacia el centro terrestre por una potencia llamada <strong><em>ākarṣaṇa-śakti</em></strong> (poder de atracción). Para un habitante de Sídney, «abajo» son sus pies y «arriba» es el cielo abierto.</p>
  <p>Cuando Śrīla Prabhupāda rechaza la «ley de la gravedad» en SB 5.23.3, no niega el fenómeno observable de que una piedra caiga al suelo en Australia; rechaza atribuir el orden de los astros a una ley impersonal ciega separada de la voluntad de Kṛṣṇa.</p>
  <div class="quote-inline">«En el Siddhānta-śiromaṇi, capítulo uno (Golādhyāya), en la sección Bhuvana-kośa, los nueve khaṇḍas se mencionan de la siguiente manera: [...] “Dentro de Bhārata-varṣa hay nueve khaṇḍas.”»<span class="cite">CC Antya 2.10, significado · <a href="https://vedabase.cc/es/cc/antya/2/10/">vedabase.cc/es/cc/antya/2/10/</a></span></div>
  <figure class="svg-fig">
    {fig6}
    <figcaption><strong>Figura 1.</strong> Dirección local de «abajo» y «arriba» en distintos puntos del globo bajo <em>ākarṣaṇa-śakti</em>.</figcaption>
  </figure>
  <p class="takeaway"><strong>En una frase:</strong> en Australia nadie está boca abajo porque en una esfera «abajo» siempre apunta hacia el centro de la Tierra.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">04</span><h3 class="arg-title">«Solo densidad y flotabilidad»: la mandarina en el agua y las mariposas</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> una mandarina con cáscara flota y pelada se hunde, y una mariposa vuela sin ser aplastada por la fuerza que retiene océanos; luego no existe gravedad, solo densidad.</div>
  <ul>
    <li><strong>La mandarina:</strong> con piel porosa atrapa aire y su densidad media es menor que la del agua, por eso flota; pelada se vuelve más densa y se hunde. El fallo es elemental: <strong>la densidad (g/cm³) es un escalar sin dirección</strong>. Para que el agua empuje hacia arriba lo menos denso (principio de Arquímedes), hace falta primero una fuerza descendente que dé peso al fluido.</li>
    <li><strong>Las mariposas:</strong> la atracción es proporcional a la masa de cada objeto. Sobre un océano de trillones de toneladas ejerce una fuerza enorme; sobre una mariposa de medio gramo ejerce apenas medio gramo de peso, que sus alas vencen empujando aire (el mismo mecanismo de vuelo que el <em>Bhāgavatam</em> menciona en aves y Prabhupāda compara con aviones en SB 5.23.3).</li>
    <li><strong>¿Es eso <em>ākarṣaṇa-śakti</em>?</strong> No. <em>Ākarṣaṇa</em> significa literalmente «atracción» (la misma raíz que <em>Saṅkarṣaṇa</em> y <em>Kṛṣṇa</em>): describe el tirón hacia el centro, no la flotabilidad sin causa.</li>
  </ul>
  <div class="quote-inline">«En este verso se responde también a la pregunta de por qué flotan las estrellas y los planetas. No se debe a la ley de la gravedad, sino a la influencia del aire. Es esa influencia lo que permite que las nubes, enormes y pesadas, floten en el aire, y que las grandes águilas vuelen por el cielo. Los aviones modernos, como los Boeings, responden a un sistema parecido...»<span class="cite">SB 5.23.3, significado · <a href="https://vedabase.cc/es/sb/5/23/3/">vedabase.cc/es/sb/5/23/3/</a></span></div>
  <p class="takeaway"><strong>En una frase:</strong> la densidad explica qué sube y qué baja dentro de un fluido, pero solo si antes existe una fuerza hacia abajo.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">05</span><h3 class="arg-title">El experimento del vaso con capas de diferente densidad</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> al verter miel, jabón, agua, aceite y alcohol en un vaso, cada líquido y objeto (tornillo, uva, tapón, corcho) ocupa su capa sin necesitar gravedad.</div>
  <p>La torre de densidades ordena los materiales por masa específica, pero no explica la orientación de la columna: <strong>¿por qué la miel se deposita en el fondo del vaso y no pegada a una pared lateral o en la tapa?</strong></p>
  <p>Porque la atracción terrestre tira hacia abajo de todos los líquidos a la vez: un centímetro cúbico de miel pesa más que uno de aceite y lo desplaza hacia arriba. Dos pruebas reproducibles separan densidad de gravedad: en una <strong>centrifugadora horizontal</strong> la miel viaja hacia la pared exterior; y en <strong>caída libre</strong> (vuelo parabólico u órbita) los líquidos conservan intacta su densidad pero dejan de formar capas verticales y flotan en esferas.</p>
  <figure class="svg-fig">
    {fig7}
    <figcaption><strong>Figura 2.</strong> La misma torre de densidades bajo atracción vertical, centrifugadora horizontal y caída libre.</figcaption>
  </figure>
  <p class="takeaway"><strong>En una frase:</strong> la densidad decide el orden de la fila; la atracción descendente decide hacia dónde apunta la fila.</p>
</section>

<!-- ==================== PARTE II ==================== -->
<div class="part-header">
  <span class="part-kicker">Parte II</span>
  <h2 class="part-title">Horizonte, óptica, aviación e ingeniería civil</h2>
</div>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">06</span><h3 class="arg-title">El horizonte siempre se ve plano desde la ventanilla de un avión</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> los pasajeros y pilotos vuelan a 10–12 km de altura y el horizonte sigue viéndose recto, prueba de que no hay curvatura.</div>
  <p>El radio terrestre (~6.371 km) es más de 500 veces mayor que la altitud de un vuelo comercial (~11 km). A esa altura la curvatura geométrica del horizonte ronda apenas <strong>1°</strong> en el campo visual, justo en el límite perceptual humano. Además, las ventanillas pequeñas, el ángulo limitado y la atmósfera dificultan apreciar un arco tan leve sin una referencia recta calibrada.</p>
  <p>Cuando se sube más alto y con lente rectilínea sin distorsión ojo de pez, la curva aparece de forma progresiva y medible: pilotos del <strong>Concorde</strong> (18 km) y del <strong>U-2</strong> (21 km) la confirmaban a simple vista; globos estratosféricos amateur (~30 km) la registran con claridad; y desde la órbita baja (<strong>ISS</strong>, 400 km) abarca ya unos 25°. Esa progresión continua solo es compatible con una esfera.</p>
  <p class="takeaway"><strong>En una frase:</strong> a 11 km la curva es de apenas 1°, pero crece de forma lineal al ganar altura hasta volverse evidente a 20–30 km.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">07</span><h3 class="arg-title">Un avión tendría que bajar el morro cada pocos segundos</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> si la Tierra es curva, un avión supersónico como el SR-71 saldría al espacio si el piloto no empujase los mandos hacia abajo constantemente.</div>
  <p>El cálculo desmonta la intuición. El SR-71 Blackbird vuela a Mach 3,2 (~1 km/s). En 2 segundos recorre 2 km; la caída geométrica de la curvatura en esa distancia es <strong>0,078 × 2² = 0,31 m</strong> (31 cm). El ángulo de ajuste es <strong>arctan(0,31 / 2.000) = 0,009°</strong>, nueve milésimas de grado. En un Boeing 747 (900 km/h) cada 2 segundos recorre 500 m y la caída es de <strong>2 cm</strong>.</p>
  <p>Además, ningún piloto corrige esto a mano: el <strong>altímetro barométrico</strong> mantiene presión atmosférica constante y hace que el avión siga automáticamente la superficie curva del geoide, ingeniería estándar desde los años veinte.</p>
  <div class="note-box"><strong>Nota de rigor metodológico (error propio corregido):</strong> en un debate previo se afirmó que «en una Tierra plana los aviones tendrían que ascender continuamente». Eso es falso: sobre un plano, la línea recta mantiene altitud constante. Hay que descartar argumentos malos incluso cuando se defiende la conclusión correcta.</div>
  <p class="takeaway"><strong>En una frase:</strong> la caída por curvatura en 2 s es de 2 cm para un avión comercial y el altímetro barométrico sigue el geoide de forma automática.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">08</span><h3 class="arg-title">Se ven ciudades y objetos al otro lado de lagos donde no deberían verse</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> fotos virales muestran Chicago desde Míchigan o torres sobre el lago Pontchartrain a distancias imposibles para una esfera de 6.371 km de radio.</div>
  <p>La distancia geométrica aproximada al horizonte en kilómetros viene dada por <strong>d ≈ 3,57 × (√h₁ + √h₂)</strong>, con alturas en metros. Además, la <strong>refracción atmosférica</strong> estándar amplía ese alcance un ~14 %, y una inversión térmica (aire cálido sobre agua fría, típica al amanecer) curva la luz por encima del horizonte y genera espejismos superiores (<em>Fata Morgana</em>).</p>
  <table class="mini-tbl">
    <thead><tr><th>Objeto de referencia</th><th>Altura</th><th>Alcance geométrico desde nivel del mar (ojo a 1,7 m)</th></tr></thead>
    <tbody>
      <tr><td>Persona</td><td>1,7 m</td><td>~9 km</td></tr>
      <tr><td>Edificio alto</td><td>100 m</td><td>~40 km</td></tr>
      <tr><td>Rascacielos</td><td>300 m</td><td>~67 km</td></tr>
      <tr><td>Willis Tower (Chicago)</td><td>442 m</td><td>~80 km (explica las fotos desde Míchigan, cortada por la base)</td></tr>
      <tr><td>Burj Khalifa</td><td>828 m</td><td>~108 km</td></tr>
      <tr><td>Everest</td><td>8.849 m</td><td>~340 km</td></tr>
    </tbody>
  </table>
  <ul>
    <li><strong>Sesgo de selección:</strong> los videos virales se graban al amanecer sobre agua fría (refracción máxima). Incluso en esas fotos de Chicago o del lago Pontchartrain, la base de los edificios y torres aparece oculta tras el agua: firma exacta de curvatura.</li>
    <li><strong>Experimento de Bedford Level (1870):</strong> Alfred Russel Wallace colocó tres marcadores equidistantes a la misma altura sobre el agua; el central apareció claramente más alto por el abombamiento terrestre y ganó la apuesta de 500 libras al terraplanista Samuel Rowbotham.</li>
    <li><strong>Test del barco:</strong> en cualquier costa, un buque que se aleja desaparece casco primero y mástil después, prueba ya citada por Aristóteles en el siglo IV a. C.</li>
  </ul>
  <p class="takeaway"><strong>En una frase:</strong> la refracción matinal extiende la vista, pero la base oculta de las torres y el experimento de Wallace confirman la curvatura.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">09</span><h3 class="arg-title">Una cámara Nikon P900/P1000 muestra estrellas «plasmáticas»</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> al hacer zoom máximo (83x–125x), las estrellas no parecen soles lejanos sino discos vibrantes de colores «como en el Génesis bíblico».</div>
  <p>Un superzoom puente enfoca mal un punto de luz diminuto a través de 10–40 km de aire turbulento. El aspecto «plasmático» suma cuatro efectos ópticos conocidos: <strong>centelleo atmosférico</strong> (capas de aire con distinto índice de refracción), <strong>aberración cromática</strong> de la lente a zoom extremo, ruido del sensor amplificado por la estabilización electrónica y desenfoque fuera de foco.</p>
  <p>Un telescopio amateur de 200–500 € con óptica apocromática muestra las mismas estrellas como puntos limpios y estables, Júpiter con bandas y cuatro lunas, y Saturno con anillos. Desde fuera de la atmósfera, Hubble y JWST no registran centelleo. En cuanto al Génesis, la exégesis cristiana clásica (Agustín, <em>De Genesi ad Litteram</em>; Tomás de Aquino) leyó ese lenguaje como fenomenológico (<em>loquens secundum apparentiam</em>), no como manual de astrofísica; el literalismo cosmológico es un fenómeno moderno del siglo XX.</p>
  <p class="takeaway"><strong>En una frase:</strong> las bolas de color de la P900/P1000 son turbulencia atmosférica y desenfoque de lente, no la forma real de las estrellas.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">10</span><h3 class="arg-title">Un nivel de burbuja o altímetro en coche no detecta curvatura</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> si se recorre una carretera recta con un nivel o un altímetro, la lectura nunca muestra una curva hacia abajo.</div>
  <p>Ese experimento usa herramientas que por diseño siguen el geoide terrestre: el <strong>nivel de burbuja</strong> se alinea con la vertical local (siempre perpendicular al radio), el <strong>altímetro barométrico</strong> sigue presión atmosférica constante y un <strong>acelerómetro</strong> solo mide cambios de velocidad, no curvatura ni movimiento uniforme.</p>
  <p>Los instrumentos que sí discriminan plano frente a esfera arrojan siempre la curva esperada: un <strong>láser horizontal</strong> en larga distancia (en el documental <em>Behind the Curve</em> de 2018 los propios terraplanistas midieron exactamente la caída de <strong>0,078 · d² m</strong>), un <strong>teodolito</strong> con tres referencias (Wallace 1870), el <strong>GPS</strong> (triangulación tridimensional continua) y un <strong>giroscopio de fibra óptica</strong>.</p>
  <p class="takeaway"><strong>En una frase:</strong> un nivel de burbuja sigue la curva local; un láser recto o un teodolito muestran enseguida que el suelo se aparta de la tangente.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">11</span><h3 class="arg-title">La ingeniería civil nunca compensa la curvatura de la Tierra</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> los arquitectos e ingenieros de puentes, túneles y trenes construyen sobre un plano y jamás incluyen la curvatura en sus cálculos.</div>
  <p>En obras cortas la corrección es minúscula y se absorbe en tolerancias normales. En grandes infraestructuras la curvatura está documentada en los planos oficiales y se verifica en la práctica:</p>
  <table class="mini-tbl">
    <thead><tr><th>Obra</th><th>Longitud / escala</th><th>Corrección por curvatura documentada</th></tr></thead>
    <tbody>
      <tr><td>Puente Verrazzano-Narrows (EE. UU.)</td><td>1.298 m</td><td>Las torres están 41 mm más separadas en la cima que en la base.</td></tr>
      <tr><td>Puente Akashi Kaikyō (Japón)</td><td>1.991 m</td><td>Las torres divergen 9 cm en la parte superior.</td></tr>
      <tr><td>Puente Humber (Reino Unido)</td><td>1.410 m</td><td>Las torres divergen 36 mm en la cima.</td></tr>
      <tr><td>Calzada del lago Pontchartrain (EE. UU.)</td><td>38,4 km</td><td>Sigue el geoide curvo; desde el centro no se ve ninguna orilla.</td></tr>
      <tr><td>Eurotúnel (Francia–Reino Unido)</td><td>50 km</td><td>Excavado desde ambos extremos; error final de encuentro: 35,8 cm.</td></tr>
      <tr><td>LHC del CERN (Suiza–Francia)</td><td>Anillo de 27 km</td><td>Corrige curvatura, mareas terrestres y tectónica para haces a 14 TeV.</td></tr>
      <tr><td>LIGO (EE. UU.)</td><td>Brazos de 4 km</td><td>Tubos rectos en 3D; los extremos quedan 1,25 m sobre el nivel local.</td></tr>
      <tr><td>Ferrocarril Transaustraliano</td><td>478 km rectos</td><td>Recto en proyección geodésica; arco real en coordenadas 3D.</td></tr>
    </tbody>
  </table>
  <p>Cientos de empresas competidoras y universidades de países rivales aplican estas mismas fórmulas a diario. Si la geometría fuera falsa, las grandes obras simplemente no encajarían.</p>
  <p class="takeaway"><strong>En una frase:</strong> puentes colgantes, túneles submarinos, CERN y LIGO incluyen la curvatura terrestre con precisión de milímetros.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">12</span><h3 class="arg-title">Satélites de globo, «ratón» en el Falcon 9 y cápsulas sin vapor</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> tres pruebas virales de que el espacio es un fraude: satélites colgados de globos, un roedor en un cohete de SpaceX y cápsulas amerizando sin nube de vapor.</div>
  <ul>
    <li><strong>Satélites «en globos»:</strong> los videos muestran globos estratosféricos reales (Project Loon a 20 km, globos meteorológicos NOAA/AEMET a 30–35 km, telescopios NASA/NSF a 40 km, plataformas HAPS o el globo chino de 2023). Su techo físico ronda los <strong>50 km</strong>; la ISS orbita a 400 km y los geoestacionarios a 35.786 km. Prueba independiente: cualquier radioaficionado con 200 € de equipo mide el <strong>corrimiento Doppler</strong> de la ISS (~28.000 km/h), mil veces mayor que el de un globo.</li>
    <li><strong>«Ratón» en el Falcon 9 (Demo-2, mayo 2020):</strong> es hielo condensado por el oxígeno líquido criogénico (-183 °C) o espuma aislante desprendiéndose en ascenso; su rotación en flujo supersónico imita movimiento. Ningún mamífero sobreviviría a 6 g, 200 dB y vacío. La espuma desprendida ya causó la pérdida del transbordador <em>Columbia</em> en 2003.</li>
    <li><strong>Cápsulas sin nube de vapor:</strong> el plasma a ~3.000 °C dura solo 6–8 min a gran altitud. Luego siguen <strong>15–20 min de descenso lento en paracaídas</strong> desde 10 km de altura que enfrían la superficie a 100–200 °C. Si el escudo ablativo (PICA-X, Avcoat) llegara al rojo vivo, los astronautas morirían dentro; además, en tomas cercanas de Crew Dragon sí se aprecia vapor leve.</li>
  </ul>
  <p class="takeaway"><strong>En una frase:</strong> cada video viral confunde un fenómeno aeroespacial ordinario (globos, hielo criogénico, enfriamiento en paracaídas) con una prueba de engaño.</p>
</section>

<!-- ==================== PARTE III ==================== -->
<div class="part-header">
  <span class="part-kicker">Parte III</span>
  <h2 class="part-title">Mapas, vuelos, rotación, magnetismo y estrellas</h2>
</div>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">13</span><h3 class="arg-title">El mapa de la Tierra plana «funciona» para orientarse</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> el disco centrado en el Polo Norte (similar al emblema de la ONU) encaja con los continentes y demuestra que el mundo es plano.</div>
  <p>Ese llamado «mapa de la Tierra plana» es en realidad la <strong>proyección azimutal equidistante</strong> de una <strong>esfera</strong>, diseñada precisamente para representar un globo en dos dimensiones manteniendo las distancias correctas solo desde su punto central (el Polo Norte).</p>
  <p>Por pura geometría proyectiva, ningún mapa plano puede trasladar una superficie esférica sin distorsión. Al alejarse del Polo Norte, la proyección azimutal estira brutalmente las longitudes este–oeste en todo el hemisferio sur, convirtiendo a Australia, Sudamérica y la Antártida en franjas deformadas.</p>
  <p class="takeaway"><strong>En una frase:</strong> el mapa favorito del terraplanismo es literalmente una proyección matemática de la esfera terrestre.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">14</span><h3 class="arg-title">Las rutas aéreas y las distancias del sur prueban un disco plano</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> los vuelos largos desvían por zonas extrañas porque en realidad siguen líneas rectas sobre un disco plano; los vuelos del sur serían coherentes con ese mapa.</div>
  <p>Ocurre exactamente lo opuesto. Las rutas largas siguen <strong>círculos máximos</strong> (<em>ortodrómicas</em>) sobre la esfera, como Madrid–Tokio pasando sobre Siberia, porque es el camino más corto en tres dimensiones. Y en el hemisferio sur la prueba es definitiva:</p>
  <ul>
    <li><strong>Sídney–Santiago de Chile:</strong> la distancia real por círculo máximo es de <strong>~11.350 km</strong> (~12,5–14 horas sin escalas, vuelos comerciales diarios de Qantas/LATAM). Sobre el disco azimutal plano supera los <strong>22.000 km</strong> (casi el doble), imposible para esos aviones sin repostar.</li>
    <li><strong>Buenos Aires–Sídney:</strong> la distancia real de círculo máximo es de <strong>~11.800 km</strong> (corrigiendo el dato erróneo de 8.700–9.000 km de una nota antigua); en el disco plano vuelve a duplicarse por encima de 22.000 km. Buenos Aires–Delhi ronda los <strong>~15.800 km</strong>.</li>
    <li><strong>Infraestructura verificable:</strong> el cable submarino directo Brasil–Angola (SACS, operativo desde 2018) y la regata en solitario Vendée Globe alrededor de la Antártida (cada cuatro años, con telemetría GPS pública) coinciden al kilómetro con la esfera y resultan imposibles en un disco gigante rodeado por un muro de hielo.</li>
  </ul>
  <p class="takeaway"><strong>En una frase:</strong> las rutas del hemisferio sur, los vuelos directos Sídney–Santiago y el cable SACS son incompatibles con el disco azimutal plano.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">15</span><h3 class="arg-title">Si la Tierra girara a miles de km/h lo sentiríamos (y el <em>Bhāgavatam</em> la deja fija)</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> nadie siente moverse a 1.600 km/h en el ecuador, y el Canto 5 afirma que Bhū-maṇḍala permanece inmóvil mientras el Sol y los astros giran.</div>
  <p>En física, el cuerpo humano no siente velocidad constante sino <strong>aceleración</strong> (igual que dentro de un avión a 900 km/h no se percibe el avance). Pero el debate tiene también una dimensión astronómica y textual precisa:</p>
  <ul>
    <li><strong>Dos giros de 24 h no se suman:</strong> por geometría, el Sol y la Tierra no pueden dar ambos una vuelta diaria independiente (si lo hicieran, el día duraría 12 h o un hemisferio quedaría siempre a oscuras).</li>
    <li><strong>Dos marcos en <em>Jyotiṣa</em>:</strong> la línea mayoritaria (<em>Sūrya-siddhānta</em>, Bhāskarācārya) mantiene la Tierra esférica quieta y hace girar el cielo por el viento cósmico (<em>pravaha-vāyu</em>); en cambio, <strong>Āryabhaṭa</strong> (siglo V, <em>Āryabhaṭīya</em>) ya explicó el ciclo diario por la rotación terrestre, como el pasajero de un barco que ve retroceder la orilla.</li>
    <li><strong>Movimientos lentos compatibles y pruebas locales:</strong> la precesión de los equinoccios (<em>ayana-calana</em>, ~25.772 años) sí coexiste con ambos marcos. Para asignar los <strong>15°/hora</strong> diarios a la Tierra, la física moderna se apoya en mediciones en el suelo sin mirar las estrellas: el <strong>péndulo de Foucault</strong>, los <strong>giroscopios láser</strong> y el <strong>efecto Coriolis</strong> (giro opuesto de los huracanes en cada hemisferio).</li>
  </ul>
  <div class="quote-inline">«De ese modo, la cuadriga del dios del Sol, quien recibe el nombre de trayīmaya porque se le adora con las palabras om bhūr bhuvaḥ svaḥ, viaja por las cuatro moradas antes mencionadas a una velocidad de 3 400 800 yojanas [43 783 300 kilómetros] por muhūrta.»<span class="cite">SB 5.21.12 · <a href="https://vedabase.cc/es/sb/5/21/12/">vedabase.cc/es/sb/5/21/12/</a></span></div>
  <figure class="svg-fig">
    {fig5}
    <figcaption><strong>Figura 3.</strong> Dos marcos de referencia (geocéntrico e inercial) para el mismo giro relativo diario y el ángulo de ~23,5°.</figcaption>
  </figure>
  <p class="takeaway"><strong>En una frase:</strong> velocidad constante no se siente; suelo fijo con cielo girando o Tierra rotando son dos marcos para el mismo giro relativo, y Foucault/Coriolis miden los 15°/h desde el suelo.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">16</span><h3 class="arg-title">Hay un solo polo celeste (Dhruvaloka), el Sol cambia de tamaño o no llega a los polos</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> las estrellas giran siempre en torno a una única estrella polar fija, y los polos helados no reciben luz solar por estar inmóviles lejos del Sol.</div>
  <ul>
    <li><strong>Dos polos celestes opuestos:</strong> desde el hemisferio norte las estrellas trazan círculos antihorarios en torno a <strong>Polaris</strong>; desde el sur (Australia, Chile, Sudáfrica) giran en sentido horario en torno a <strong>Sigma Octantis</strong>, y constelaciones como la Cruz del Sur resultan invisibles desde Europa. Un disco plano único solo admite un centro de giro.</li>
    <li><strong>Tamaño angular del Sol y eclipses:</strong> sobre un disco con un Sol cercano moviéndose en círculo, su tamaño aparente cambiaría mucho a lo largo del día. Con filtro solar, su diámetro angular permanece constante en <strong>0,53°</strong> de salida a puesta. Y la sombra proyectada sobre la Luna en los eclipses es siempre <strong>circular</strong> desde cualquier ángulo (solo una esfera lo logra).</li>
    <li><strong>Los polos sí tienen sol:</strong> tanto el Polo Norte como el Sur reciben <strong>seis meses continuos de luz solar</strong> y seis de noche por la inclinación relativa de ~23,5° (el ciclo anual <em>uttarāyaṇa</em> / <em>dakṣiṇāyana</em> de SB 5.21.4). Son fríos porque la luz llega rasante y calienta poco.</li>
    <li><strong>Sobre Dhruvaloka:</strong> la palabra sánscrita <em>dhruva</em> significa «fijo, inamovible». En el <em>Bhāgavatam</em> Dhruvaloka es el pivote inmóvil durante todo el <em>kalpa</em>; en astronomía observacional la estrella visible Polaris sí deriva lentamente por precesión milenaria.</li>
  </ul>
  <div class="quote-inline">«Establecida por la suprema voluntad de la Suprema Personalidad de Dios, la Estrella Polar, el planeta de Mahārāja Dhruva, brilla constantemente como pivote central en torno al que giran todas las estrellas y planetas. El muy poderoso factor tiempo, que es invisible y jamás duerme, hace que esos astros giren sin cesar en torno a ella.»<span class="cite">SB 5.23.2 · <a href="https://vedabase.cc/es/sb/5/23/2/">vedabase.cc/es/sb/5/23/2/</a></span></div>
  <p class="takeaway"><strong>En una frase:</strong> dos polos celestes con giro opuesto, un Sol constante de 0,53°, eclipses circulares y seis meses de sol polar refutan un disco plano único.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">17</span><h3 class="arg-title">La brújula apunta al Monte Meru o a la montaña magnética <em>Rupes Nigra</em></h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> el magnetismo de la Tierra plana se explica porque en el centro del disco hay una enorme montaña magnética (Sumeru o <em>Rupes Nigra</em>) que atrae todas las brújulas.</div>
  <ul>
    <li><strong>Ausencia en los <em>Vedas</em>:</strong> ni los <em>Vedas</em>, ni el <em>Śrīmad-Bhāgavatam</em> ni el <em>Sūrya-siddhānta</em> afirman que la brújula apunte a Meru. En el <em>Bhāgavatam</em>, Sumeru está hecho de <strong>oro puro</strong> (SB 5.16.7), un metal no magnético. El imán (<em>ākarṣa</em>) se cita como metáfora de que la materia obedece a una causa superior (SB 4.11.17).</li>
    <li><strong>El polo magnético se mueve:</strong> la aguja no apunta al Polo Norte geográfico/celeste (el eje fijo hacia Dhruva), sino al <strong>polo norte magnético</strong> de <em>bhū-gola</em>, que se ha desplazado más de 2.000 km desde Canadá hacia Siberia en el último siglo (~40–50 km/año). Por eso en latitudes medias funciona bien (declinación pequeña) y cerca de los polos pierde fiabilidad.</li>
    <li><strong><em>Rupes Nigra</em> no es védica:</strong> esa «Roca Negra» magnética en el Polo Norte pertenece exclusivamente a la cartografía europea medieval y renacentista (<em>Inventio Fortunata</em>, siglo XIV, y mapas árticos de Mercator de 1569 y 1595).</li>
  </ul>
  <div class="quote-inline">«Mi querido Dhruva, la Suprema Personalidad de Dios está libre de la contaminación de las modalidades materiales de la naturaleza. Él es la causa remota de la creación de esta manifestación cósmica material, pues da el impulso que produce muchas otras causas y efectos, haciendo que todo el universo se mueva, como un hierro movido por la fuerza intrínseca de un imán.»<span class="cite">SB 4.11.17 · <a href="https://vedabase.cc/es/sb/4/11/17/">vedabase.cc/es/sb/4/11/17/</a></span></div>
  <div class="quote-inline"><span class="orig-en">Tamāla Kṛṣṇa: «So something's wrong with their instrument. When they fly from Los Angeles and their compass...»<br>Śrīla Prabhupāda: «Nothing is wrong. From their estimate it is all right. But there is superior power.»</span><span class="trad-es">Traducción fiel: «Entonces algo falla en su instrumento...» / «No falla nada. Desde su estimación está bien. Pero hay un poder superior.»</span><span class="cite">Conversación en Vṛndāvana, 3 de julio de 1977 · <a href="https://vedabase.cc/transcripts/770703dcvrn/">770703dcvrn</a></span></div>
  <figure class="svg-fig">
    {fig9}
    <figcaption><strong>Figura 4.</strong> Eje celeste fijo (Meru / Dhruva), polo norte magnético móvil de <em>bhū-gola</em> y origen europeo de <em>Rupes Nigra</em>.</figcaption>
  </figure>
  <p class="takeaway"><strong>En una frase:</strong> la brújula sigue el campo magnético móvil de <em>bhū-gola</em> (no a Meru), y <em>Rupes Nigra</em> es cartografía europea del siglo XVI ajena a los <em>Vedas</em>.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">18</span><h3 class="arg-title">Diez predicciones del modelo plano contrastadas con la observación</h3></div>
  <div class="arg-claim"><span class="field-label">Criterio científico (Lakatos y navaja de Occam):</span> un modelo sólido hace predicciones comprobables. El terraplanismo necesita un parche <em>ad hoc</em> distinto para cada observación; la esfera las explica todas con una sola geometría.</div>
  <table class="mini-tbl">
    <thead><tr><th>#</th><th>Predicción de un disco plano</th><th>Observación verificable</th></tr></thead>
    <tbody>
      <tr><td>1</td><td>Rutas aéreas más cortas = líneas rectas en el mapa.</td><td>Son círculos máximos (Madrid–Tokio sobre Siberia).</td></tr>
      <tr><td>2</td><td>Un único centro de rotación de estrellas.</td><td>Dos polos opuestos: Polaris (norte) y Sigma Octantis (sur).</td></tr>
      <tr><td>3</td><td>El Sol cambia mucho de tamaño angular al alejarse.</td><td>Constante en 0,53° durante todo el día.</td></tr>
      <tr><td>4</td><td>Sombra elíptica o lineal en eclipses lunares.</td><td>Siempre circular desde cualquier orientación.</td></tr>
      <tr><td>5</td><td>Plomada inclinada hacia el centro de masa del disco.</td><td>Siempre perpendicular a la superficie local.</td></tr>
      <tr><td>6</td><td>Horizonte potencialmente infinito en aire limpio.</td><td>Limitado a 3,57 × √h km por la curvatura.</td></tr>
      <tr><td>7</td><td>Sombras solares al mediodía convergentes a poca altura.</td><td>Paralelas (experimento de Eratóstenes, 240 a. C.).</td></tr>
      <tr><td>8</td><td>Las mismas constelaciones visibles desde cualquier lugar.</td><td>La Cruz del Sur es invisible desde el norte.</td></tr>
      <tr><td>9</td><td>Imposible un cable directo Brasil–Angola tan corto.</td><td>Cable submarino SACS operativo desde 2018.</td></tr>
      <tr><td>10</td><td>Circunnavegación antártica rápida imposible.</td><td>Regata Vendée Globe disputada cada 4 años con GPS público.</td></tr>
    </tbody>
  </table>
  <p class="takeaway"><strong>En una frase:</strong> diez de diez predicciones propias del disco plano fallan frente a pruebas cotidianas reproducibles sin depender de ninguna agencia espacial.</p>
</section>

<!-- ==================== PARTE IV ==================== -->
<div class="part-header">
  <span class="part-kicker">Parte IV</span>
  <h2 class="part-title">Cosmología del <em>Śrīmad-Bhāgavatam</em> y lecturas literalistas</h2>
</div>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">19</span><h3 class="arg-title">El Canto 5 describe <em>Bhū-maṇḍala</em> plano, luego nuestra Tierra es plana</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> el <em>Bhāgavatam</em> habla de un disco circular con siete islas y océanos concéntricos; aceptar un planeta esférico sería contradecir las Escrituras.</div>
  <p>Este error confunde tres escalas distintas que el propio sánscrito nombra con palabras diferentes: <strong><em>brahmāṇḍa</em></strong> (esfera universal hueca de 500 millones de <em>yojanas</em> de diámetro), <strong><em>Bhū-maṇḍala</em></strong> (<em>maṇḍala</em> = disco plano horizontal que atraviesa el ecuador de esa esfera, con Jambūdvīpa en el centro y Lokāloka a 125 millones de <em>yojanas</em> de Sumeru) y <strong><em>bhū-gola</em></strong> (<em>gola</em> = esfera/globo, nuestro planeta físico en el <em>Sūrya-siddhānta</em> y el <em>Siddhānta-śiromaṇi</em>).</p>
  <p>Incluso dentro del propio Quinto Canto, SB 5.21.8–9 describe que donde sale el Sol hay puesta diametralmente opuesta y donde es mediodía hay medianoche al otro lado, comportamiento propio de una esfera iluminada por un Sol lejano.</p>
  <div class="quote-inline">«El sistema planetario conocido como Bhū-maṇḍala tiene la forma de una flor de loto, y sus siete islas son como el verticilo de esa flor. En el centro de ese verticilo está la isla de Jambūdvīpa, que mide un millón de yojanas [unos trece millones de kilómetros] de largo y de ancho. Jambūdvīpa es redonda como la hoja de una flor de loto.»<span class="cite">SB 5.16.5 · <a href="https://vedabase.cc/es/sb/5/16/5/">vedabase.cc/es/sb/5/16/5/</a></span></div>
  <div class="quote-inline">«Después de mucha reflexión, su conclusión ha sido que la distancia entre Sumeru y la montaña Lokāloka es un cuarto del diámetro del universo, o, en otras palabras, 125 000 000 yojanas [mil seiscientos millones de kilómetros].»<span class="cite">SB 5.20.38 · <a href="https://vedabase.cc/es/sb/5/20/38/">vedabase.cc/es/sb/5/20/38/</a></span></div>
  <div class="quote-inline">«Si los habitantes de un país ven las primeras luces del Sol, en los países diametralmente opuestos a ese punto se verá el Sol ponerse; y si se traza una línea recta desde un punto en que el Sol señala el mediodía, para los habitantes del país que se encuentre en el extremo contrario de esa línea será medianoche.»<span class="cite">SB 5.21.9 · <a href="https://vedabase.cc/es/sb/5/21/8-9/">vedabase.cc/es/sb/5/21/8-9/</a></span></div>
  <figure class="svg-fig">
    {fig2}
    <figcaption><strong>Figura 5.</strong> Las tres escalas cósmicas: esfera universal (<em>brahmāṇḍa</em>), disco horizontal (<em>Bhū-maṇḍala</em>) y globo terrestre (<em>bhū-gola</em>).</figcaption>
  </figure>
  <p class="takeaway"><strong>En una frase:</strong> <em>Bhū-maṇḍala</em> es el disco horizontal de todo el sistema planetario, no el pequeño planeta esférico (<em>bhū-gola</em>) en el que caminamos.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">20</span><h3 class="arg-title">Los Himalayas de 10.000 <em>yojanas</em> y los 14 planos desmienten la geografía moderna</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> los mapas actuales solo muestran un Everest de 8,85 km, no cordilleras de 129.000 km ni catorce planos; luego la geografía científica oculta continentes enteros.</div>
  <p>El <em>Bhāgavatam</em> describe simultáneamente una escala cósmica (<em>Niṣadha, Hemakūṭa e Himālaya</em> de 10.000 <em>yojanas</em>, SB 5.16.9) y su puente directo con la geografía real de la India: la rama <em>Alakanandā</em> del Ganges cruza Bhārata-varṣa hacia el océano salado (identificado por Prabhupāda con Gaṅgā-sāgara y Prayāga, SB 5.17.9), y el texto enumera ríos y montes reales como Govardhana, Vindhya, Yamunā, Godāvarī, Narmadā, Kāverī y Sindhu (SB 5.19.16–18).</p>
  <p>Los catorce planos (<em>lokas</em>) se ordenan según conciencia, karma y tipo de cuerpo. En <em>Kali-yuga</em> solo percibimos la franja física y visible de Bhārata-varṣa; las dimensiones superiores de <em>Bhū-maṇḍala</em> operan en niveles sutiles inaccesibles a nuestros sentidos actuales.</p>
  <div class="quote-inline">«En el momento actual, Bhārata-bhūmi, o Bhārata-varṣa, es una pequeña extensión de tierra que va desde las montañas Himalayas hasta el cabo Comorín.»<span class="cite">SB 5.4.9, significado · <a href="https://vedabase.cc/es/sb/5/4/9/">vedabase.cc/es/sb/5/4/9/</a></span></div>
  <div class="quote-inline">«Las dimensiones que se han dado en estos versos, como 10 000 y 100 000 yojanas, deben considerarse correctas, pues proceden de Śukadeva Gosvāmī. Con nuestro conocimiento experimental no podemos certificar ni desmentir las afirmaciones del Śrīmad-Bhāgavatam. Simplemente debemos escuchar esas afirmaciones de labios de las autoridades.»<span class="cite">SB 5.16.10, significado · <a href="https://vedabase.cc/es/sb/5/16/10/">vedabase.cc/es/sb/5/16/10/</a></span></div>
  <figure class="svg-fig">
    {fig4}
    <figcaption><strong>Figura 6.</strong> Correspondencia entre el <em>Himālaya</em> cósmico y los Himalayas físicos de la India unidos por el Ganges (<em>Alakanandā</em>).</figcaption>
  </figure>
  <p class="takeaway"><strong>En una frase:</strong> el <em>Bhāgavatam</em> conecta la escala cósmica con la India física; la falta de percepción en <em>Kali-yuga</em> no prueba una conspiración cartográfica.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">21</span><h3 class="arg-title">La Tierra flota sobre un océano plano y Ananta Śeṣa sostiene un disco plano</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> los pasatiempos de Varāhadeva rescatando la Tierra de las aguas y de Ananta Śeṣa sosteniendo <em>Bhū-maṇḍala</em> prueban que nuestro planeta descansa plano sobre el agua.</div>
  <p>Esta lectura mezcla dos aguas distintas y dos escalas: el océano salado <em>Lavaṇodadhi</em> rodea Jambūdvīpa en el plano medio (SB 5.20.2), mientras que el <strong>Océano Garbhodaka</strong> yace <strong>100.000 <em>yojanas</em> abajo</strong> (70.000 hasta Pātāla más 30.000 hasta Ananta Śeṣa, SB 5.24.7 y 5.25.1). Ananta Śeṣa no es un pilar mecánico sino la potencia <em>Saṅkarṣaṇa</em>, que sostiene todo el <em>kṣiti-maṇḍalam</em> como una semilla de mostaza blanca.</p>
  <p>Asimismo, el pasatiempo de Śrī Varāha rescatando la Tierra (<em>mahīm</em>) en la devastación cósmica describe una intervención divina trascendental sobre la totalidad del sistema afectado (SB 3.13.31, significado), no una prueba hidroestática de que el planeta actual sea plano sobre agua líquida ordinaria.</p>
  <div class="quote-inline">«El avatāra Jabalí, con gran facilidad, tomó la Tierra sobre Sus colmillos, y la sacó del agua. De este modo, Su presencia era esplendorosa.»<span class="cite">SB 3.13.31 · <a href="https://vedabase.cc/es/sb/3/13/31/">vedabase.cc/es/sb/3/13/31/</a></span></div>
  <div class="quote-inline">«Śukadeva Gosvāmī continuó: Este gran universo, que reposa sobre una de las miles de capuchas del Señor Anantadeva, es como una semilla de mostaza blanca. Comparado con la capucha del Señor Ananta, su tamaño es infinitesimal.»<span class="cite">SB 5.25.2 · <a href="https://vedabase.cc/es/sb/5/25/2/">vedabase.cc/es/sb/5/25/2/</a></span></div>
  <p class="takeaway"><strong>En una frase:</strong> <em>Lavaṇodadhi</em> y el Océano Garbhodaka están separados por 100.000 <em>yojanas</em>, y el sostén de Ananta Śeṣa es energético, no un suelo mecánico bajo un plato.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">22</span><h3 class="arg-title">Los Pāṇḍavas gobernaron Jambūdvīpa: el ensayo <em>Sailing to Jambūdvīpa</em></h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> en <em>Sailing to Jambūdvīpa</em> (Parte 1, 2015, <em>iskcon-truth.com</em>), Māyeśvara dāsa sostiene que el <em>Bhāgavatam</em> avala el terraplanismo moderno y que las demás divisiones de Bhārata-varṣa y Jambūdvīpa podrían alcanzarse en barco.</div>
  <p>Conviene conceder dos puntos honestos al ensayo: en el Canto 5 <em>Bhū-maṇḍala</em> se describe como un disco circular plano, y dibujar una esfera azul flotando sobre un océano salado (como en cierta animación) es una licencia gráfica discutible. Sin embargo, el resto de la tesis cae por <strong>siete fallos concretos</strong>:</p>
  <ol>
    <li><strong>Autorrefutación con el <em>Golādhyāya</em>:</strong> cita CC Antya 2.10, donde Prabhupāda remite al <em>Siddhānta-śiromaṇi</em>, cap. 1 (<em>Golādhyāya</em>). Esa palabra significa literalmente «Capítulo sobre la Esfera»: la misma obra que describe los nueve <em>khaṇḍas</em> demuestra que nuestra Tierra es esférica y se sostiene por <em>ākarṣaṇa-śakti</em>.</li>
    <li><strong>Omisiones selectivas de Prabhupāda:</strong> calla que en SB 1.12.5 Prabhupāda define <em>jambū-dvīpa</em> como «el globo o planeta en el que residimos», en SB 1.16.12 identifica los <em>varṣas</em> con continentes modernos, y en <em>770705dcvrn</em> rechaza tanto «plana» como «redonda» ante el principio de <em>acintya</em>.</li>
    <li><strong>Choque con el terraplanismo de 2015:</strong> internet coloca el Ártico en el centro y un Sol de ~50 km a ~5.000 km de altura. El <em>Bhāgavatam</em> coloca a Sumeru en el centro de Ilāvṛta-varṣa, a Bhārata-varṣa en el sur y una órbita solar de 95.100.000 <em>yojanas</em> (SB 5.21.7).</li>
    <li><strong>Pruebas previas a la NASA:</strong> dos polos celestes opuestos, ocasos reales a 0°, sol de medianoche antártico y vuelos Sídney–Santiago refutan un disco plano único sin citar a ninguna agencia espacial.</li>
    <li><strong>El viaje en barco se contradice solo:</strong> el pasaje del <em>Mārkaṇḍeya Purāṇa</em> citado por el propio autor llama a las nueve divisiones «mutuamente inaccesibles», y tampoco hay cordilleras físicas de 129.000 km bloqueando los vuelos actuales sobre el Everest.</li>
    <li><strong>Uso forzado de los Pāṇḍavas (<em>Vana Parva</em>):</strong> los Pāṇḍavas y Parīkṣit gobernaban Jambūdvīpa por tributo simbólico (<em>balim</em>, clase 740109sbla) en una era donde los semidioses aún se hacían visibles; sus viajes guiados por sabios no prueban que hoy sea navegable en barco común.</li>
    <li><strong>Lectura forzada de 1977 sobre Varāhadeva:</strong> aquella charla aclaró qué levantó Varāha en SB 3.13.41, sin respaldar el terraplanismo moderno de internet.</li>
  </ol>
  <div class="quote-inline">«Entonces Mahārāja Parīkṣit conquistó todas las partes del planeta terrenal —Bhadrāśva, Ketumāla, Bharata, la porción septentrional de Kurujāṅgala, Kimpuruṣa, etc.— y exigió tributos a sus respectivos gobernantes.»<span class="cite">SB 1.16.12 · <a href="https://vedabase.cc/es/sb/1/16/12/">vedabase.cc/es/sb/1/16/12/</a></span></div>
  <div class="quote-inline">«Entre los nueve varṣas, a la región que recibe el nombre de Bhārata-varṣa se la considera el campo de las actividades fruitivas. Los sabios eruditos y personas santas declaran que los otros ocho varṣas son para personas piadosas muy elevadas, quienes, tras regresar de los planetas celestiales, disfrutan del resto de los resultados de sus actividades piadosas en esos ocho varṣas terrenales.»<span class="cite">SB 5.17.11 · <a href="https://vedabase.cc/es/sb/5/17/11/">vedabase.cc/es/sb/5/17/11/</a></span></div>
  <div class="quote-inline">«Allí no se permite ninguna entrada forzosa. Los insignificantes científicos e ingenieros materiales que han descubierto vehículos para viajar unos pocos miles de kilómetros por el espacio exterior no serán admitidos. Ese no es el modo de llegar a los planetas superiores. Uno debe cualificarse para entrar en tales planetas dichosos mediante el sacrificio y el servicio.»<span class="cite">SB 1.12.5, significado · <a href="https://vedabase.cc/es/sb/1/12/5/">vedabase.cc/es/sb/1/12/5/</a></span></div>
  <figure class="svg-fig">
    {fig10}
    <figcaption><strong>Figura 7.</strong> Comparación entre <em>Sailing to Jambūdvīpa</em> (terraplanismo de 2015), la astronomía india clásica y el Quinto Canto.</figcaption>
  </figure>
  <p class="takeaway"><strong>En una frase:</strong> convertir <em>Bhū-maṇḍala</em> en un disco navegable en barco contradice al mismo tiempo la observación diaria, el <em>Golādhyāya</em> y el propio <em>Bhāgavatam</em>.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">23</span><h3 class="arg-title">Richard L. Thompson (Sadāpūta dāsa) y la astronomía védica apoyan la Tierra plana</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> los eruditos vaiṣṇavas que defienden la cosmología del Quinto Canto respaldan en el fondo el modelo literal de Tierra plana.</div>
  <p>Es exactamente al revés. Richard L. Thompson (Sadāpūta dāsa), doctor en matemáticas por Cornell y cofundador del Bhaktivedanta Institute, dedicó tres libros (<em>Vedic Cosmography and Astronomy</em>, 1989; <em>Mysteries of the Sacred Universe</em>, 2000; <em>Maya: The World as Virtual Reality</em>, 2003) a demostrar que el Quinto Canto <strong>no es un modelo ingenuo de Tierra plana</strong>.</p>
  <p>Su análisis muestra que <em>Bhū-maṇḍala</em> codifica simultáneamente cuatro marcos complementarios: (1) una proyección polar estereográfica del globo terrestre (como un astrolabio medieval), (2) un mapa del <strong>plano de la eclíptica</strong> del sistema solar donde los anillos insulares corresponden a órbitas planetarias, (3) una geografía topográfica del sur y centro de Asia y (4) un mapa de planos superiores de los semidioses. Subraya además que los textos astronómicos védicos canónicos como el <em>Sūrya-siddhānta</em> tratan explícitamente la Tierra como un globo fijo en el espacio para calcular eclipses con precisión.</p>
  <p class="takeaway"><strong>En una frase:</strong> Sadāpūta dāsa demostró con rigor matemático que la cosmología del <em>Bhāgavatam</em> integra esfericidad terrestre, eclíptica y dimensiones superiores, no terraplanismo literal.</p>
</section>

<!-- ==================== PARTE V ==================== -->
<div class="part-header">
  <span class="part-kicker">Parte V</span>
  <h2 class="part-title">Lo que Śrīla Prabhupāda enseñó realmente y método vaiṣṇava</h2>
</div>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">24</span><h3 class="arg-title">Śrīla Prabhupāda enseñó que la Tierra es plana como un plato</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> defender que la Tierra es redonda equivale a contradecir al fundador-ācārya de ISKCON.</div>
  <p>Esta afirmación ignora su declaración escrita más directa al respecto. El <strong>3 de octubre de 1976</strong>, desde Vṛndāvana, Śrīla Prabhupāda respondió a una carta de Mādhava sobre la forma del universo y distinguió con claridad entre la apariencia local y la forma real del planeta. Si creyera que la Tierra es literalmente plana, la frase <em>«appears flat, but it is round»</em> carecería por completo de sentido.</p>
  <div class="quote-inline"><span class="orig-en">"Some portion of the earth is flat. When you stand in any place you see flat, so for us to some extent it appears flat, but it is round. Simply keep faith that whatever we describe, that is a fact. After all, we are an insignificant creature in the universe, so whether you take the modern scientists or Sukadeva Goswami, it is inconceivable. It is best to keep faith in Sukadeva Goswami, because actually our only business is to go back to home, back to Godhead. So whether Sukadeva Goswami or the modern scientists are right or wrong, it is nothing interesting to us. We want to go back to home, back to Godhead—yanti mad-yajino'pi mam. [...] P.S. Bharata-varsa in 5th Canto refers to the whole earth"</span><span class="trad-es">Traducción fiel: «Alguna porción de la Tierra es plana. Cuando uno está de pie en cualquier lugar la ve plana, así que para nosotros en cierta medida parece plana, pero es redonda. Simplemente mantén fe en que lo que describimos es un hecho. Al fin y al cabo, somos criaturas insignificantes en el universo, así que tanto si tomas a los científicos modernos como a Śukadeva Gosvāmī, es inconcebible. Es mejor mantener fe en Śukadeva Gosvāmī, porque en realidad nuestro único deber es volver a casa, de vuelta a Dios. Así que si Śukadeva Gosvāmī o los científicos modernos tienen razón o se equivocan, no nos interesa. Queremos volver a casa, de vuelta a Dios: yānti mad-yājino 'pi mām. [...] P. D. Bhārata-varṣa en el 5.º Canto se refiere a toda la Tierra.»</span><span class="cite">Carta a Mādhava, 3 de octubre de 1976 (Vṛndāvana) · <a href="https://vedabase.cc/letters/letter-to-madhava-4/">vedabase.cc/letters/letter-to-madhava-4/</a></span></div>
  <p class="takeaway"><strong>En una frase:</strong> en su propia carta de 1976, Śrīla Prabhupāda escribió sin ambigüedad: «en cierta medida parece plana, pero es redonda».</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">25</span><h3 class="arg-title">Śrīla Prabhupāda criticó la gravedad y la NASA, luego apoya el terraplanismo</h3></div>
  <div class="arg-claim"><span class="field-label">Argumento:</span> dado que Prabhupāda cuestionó a los científicos modernos y citó el Quinto Canto contra la gravedad ciega, cualquier crítica al terraplanismo traiciona su postura.</div>
  <p>En las citas documentadas de 1975–1977 se aprecia una prioridad muy concreta: Prabhupāda no fundó un partido terraplanista; atacó la soberbia empirista que pretende explicar el cosmos sin Kṛṣṇa y subrayó que la estructura total de la creación es <strong><em>acintya</em></strong> (inconcebible) para los sentidos limitados. De hecho, en el propio significado de SB 5.16.1 usó sin problema la cifra moderna de 150 millones de kilómetros (93 millones de millas) como radio de Bhū-maṇḍala.</p>
  <div class="quote-inline">«En este verso se explica que el sistema planetario conocido como Bhū-maṇḍala se extiende hasta los límites alcanzados por la luz del Sol. Según la ciencia moderna, la luz del Sol llega a la Tierra desde una distancia de 150 000 000 de kilómetros. Ateniéndonos a esa información actual, esos 150 000 000 de kilómetros pueden considerarse el radio de Bhū-maṇḍala.»<span class="cite">SB 5.16.1, significado · <a href="https://vedabase.cc/es/sb/5/16/1/">vedabase.cc/es/sb/5/16/1/</a></span></div>
  <div class="quote-inline"><span class="orig-en">Prabhupāda: "No, no. Formerly they were under the impression the world is flat. And now they are saying round. So what they'll say after few years?" [...] Bhakti-prema: "Everything we conceived, that is wrong?" / Prabhupāda: "Everything you conceived, that is wrong."</span><span class="trad-es">Traducción fiel: «No, no. Antes tenían la impresión de que el mundo es plano. Y ahora dicen que es redondo. Así que, ¿qué dirán dentro de unos pocos años?» / «¿Todo lo que concebimos está mal?» / «Todo lo que habéis concebido está mal.»</span><span class="cite">Conversación en Vṛndāvana, 5 de julio de 1977 · <a href="https://vedabase.cc/transcripts/770705dcvrn/">770705dcvrn</a></span></div>
  <p class="takeaway"><strong>En una frase:</strong> criticar la arrogancia materialista y señalar los límites del empirismo no equivale a avalar las teorías terraplanistas de internet.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">26</span><h3 class="arg-title">Conclusión epistémica y método vaiṣṇava</h3></div>
  <div class="arg-claim"><span class="field-label">Patrón común:</span> las objeciones terraplanistas analizadas en todo este compendio repiten siempre la misma estructura en cinco pasos.</div>
  <ol>
    <li>Señalan un <strong>fenómeno físico real</strong> (refracción matinal, aberración cromática de cámara, hielo en un cohete, flotabilidad de una mandarina, apariencia plana a poca altura).</li>
    <li>Lo <strong>sobredimensionan</strong> sacándolo de escala o de contexto.</li>
    <li>Dan un <strong>salto no justificado</strong> hasta la tesis «la Tierra es plana».</li>
    <li><strong>Ignoran el experimento paralelo riguroso</strong> (teodolito de Wallace, telescopio apocromático, vuelos Sídney–Santiago, ingeniería de puentes y túneles, efecto Doppler).</li>
    <li>Cuando los datos contradicen el modelo, invocan una <strong>conspiración mayor no falsable</strong>.</li>
  </ol>
  <p>En terminología védica, una tesis no falsable basada en parches sucesivos no es <em>jñāna</em> (conocimiento), sino <em>kalpanā</em> (imaginación especulativa). La cosmología del <em>Śrīmad-Bhāgavatam</em> conserva todo su vigor en su nivel propio (<em>aprākṛta-darśana</em> y orden teocéntrico sostenido por Kṛṣṇa) sin necesidad de aliarse con argumentos físicos deficientes. Como hicieron los <em>ācāryas</em> clásicos, ambas esferas pueden distinguirse con honestidad y sin confusión de categorías.</p>
  <figure class="svg-fig">
    {fig8}
    <figcaption><strong>Figura 8.</strong> Diferencia entre el falso dilema moderno (terraplanismo vs. materialismo) y el enfoque de Śrīla Prabhupāda.</figcaption>
  </figure>
  <p class="takeaway"><strong>En una frase:</strong> una posición no falsable es <em>kalpanā</em>, no <em>jñāna</em>; honrar al <em>Bhāgavatam</em> exige rigor tanto al leer los textos como al evaluar la evidencia física.</p>
</section>

<footer class="footer-note">
  <strong>Fuentes verificadas:</strong> todas las citas escriturales en español proceden literalmente de <a href="https://vedabase.cc/es/">vedabase.cc/es</a> (<em>BG 15.13; CC Antya 2.10; SB 1.12.5, 1.16.12, 3.13.31, 4.11.17, 5.4.9, 5.16.1, 5.16.5, 5.16.10, 5.17.11, 5.20.38, 5.21.8–9, 5.21.12, 5.23.2, 5.23.3, 5.25.2</em>), la carta a Mādhava del 3 de octubre de 1976 procede de <a href="https://vedabase.cc/letters/letter-to-madhava-4/">vedabase.cc/letters/letter-to-madhava-4/</a> y las transcripciones de 1977 de <a href="https://vedabase.cc/transcripts/770703dcvrn/">770703dcvrn</a> y <a href="https://vedabase.cc/transcripts/770705dcvrn/">770705dcvrn</a>. Recopilación construida a partir de tus archivos de Kavya (<em>tierra-plana-objeciones-tecnicas</em>, <em>terraplanismo</em>, <em>Vedic Cosmology - Earth Round Not Flat</em>), tus notas en <em>notes/</em> (<em>Richard Thompson / Sadāpūta dāsa</em>) y <em>cosmologia-bhagavatam</em>. Composición en EB Garamond.
</footer>

</body>
</html>
"""


def main():
    html = build_html()
    HTML_OUT.write_text(html, encoding="utf-8")
    print(f"Wrote {HTML_OUT} ({len(html):,} chars)")

    cleaned = re.sub(r"<svg.*?</svg>", "", html, flags=re.S)
    no_quotes = re.sub(r'<div class="quote-inline">.*?</div>', "", cleaned, flags=re.S)
    em_hits = [ln for ln in no_quotes.splitlines() if "—" in ln]
    print(f"EM_DASHES_OUTSIDE_QUOTES: {len(em_hits)}")
    if em_hits:
        for ln in em_hits[:5]:
            print("  EM_HIT:", ln.strip()[:120])

    bad_glyphs = [g for g in ("✦", "♦") if g in cleaned]
    print(f"MISSING_GLYPH_HITS: {bad_glyphs}")

    vedabase_io_hits = len(re.findall(r"vedabase\.io", cleaned, re.I))
    print(f"VEDABASE_IO_HITS: {vedabase_io_hits}")

    banned = [
        "cabe destacar", "es importante señalar", "en definitiva", "a fin de cuentas",
        "no se trata solo de", "sumérgete", "adéntrate", "tapiz", "vertiginoso",
        "fascinante", "asombroso", "sin fisuras", "vanguardia", "sinergia",
        "un sinfín de", "una miríada de", "robusto", "acelerado mundo de hoy",
    ]
    low = no_quotes.lower()
    banned_hits = [w for w in banned if w in low]
    print(f"BANNED_CLICHE_HITS: {banned_hits}")

    res = subprocess.run(
        ["weasyprint", str(HTML_OUT), str(PDF_OUT)],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        print("WEASYPRINT STDERR:\n", res.stderr)
        raise SystemExit(res.returncode)
    if res.stderr.strip():
        print("WEASYPRINT WARNINGS:\n", res.stderr.strip()[:2000])
    print(f"Built {PDF_OUT} ({PDF_OUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
