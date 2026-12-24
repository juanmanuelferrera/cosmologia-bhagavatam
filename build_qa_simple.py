#!/usr/bin/env python3
"""Build simple progressive Q&A booklet: 'Cosmología del Śrīmad-Bhāgavatam: Preguntas y respuestas'."""

from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent
DIAG = ROOT / "diagrams"
ASSETS = ROOT / "assets"
FONTS = ASSETS / "fonts"
HTML_OUT = ROOT / "qa_simple.html"
PDF_OUT = ROOT / "Cosmologia-Bhagavatam-Preguntas-y-Respuestas.pdf"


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
  margin: 16.5mm 16mm 17mm 16mm;
  background: #FFFFFF;
  @top-right {{
    content: "Cosmología del Śrīmad-Bhāgavatam · Preguntas y respuestas";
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
  margin: 14mm 16mm 16mm 16mm;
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
  font-size: 9.9pt;
  line-height: 1.42;
  hyphens: auto;
  -webkit-font-smoothing: antialiased;
}}

/* Minimalist header banner on Page 1 */
.title-banner {{
  background: #FAF6EE;
  border-top: 1.2pt solid #A8823A;
  border-bottom: 0.8pt solid #A8823A;
  padding: 6mm 6mm 5.2mm 6mm;
  margin: 0 0 6mm 0;
  overflow: hidden;
}}

.banner-medallion {{
  float: right;
  width: 24mm;
  height: 24mm;
  border-radius: 50%;
  border: 1pt solid #A8823A;
  padding: 1mm;
  background: #FFFFFF;
  margin: 0 0 0 5mm;
}}

.banner-medallion img {{
  display: block;
  width: 100%;
  height: 100%;
  border-radius: 50%;
  object-fit: cover;
}}

.banner-kicker {{
  font-size: 7.2pt;
  font-weight: 500;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: #A8823A;
  margin: 0 0 1.4mm 0;
}}

.banner-title {{
  font-size: 20pt;
  font-weight: 500;
  line-height: 1.12;
  color: #6E2C10;
  margin: 0 0 1.4mm 0;
}}

.banner-subtitle {{
  font-size: 10.6pt;
  font-style: italic;
  color: #3A322C;
  margin: 0 0 2.4mm 0;
}}

.banner-intro {{
  font-size: 8.7pt;
  line-height: 1.38;
  color: #5E5650;
  margin: 0;
  clear: none;
}}

/* Question block */
.qa-block {{
  margin: 0 0 5.4mm 0;
  padding-bottom: 4mm;
  border-bottom: 0.35pt solid #E3D6BC;
}}

.qa-block:last-of-type {{
  border-bottom: none;
}}

.q-header {{
  display: block;
  margin: 0 0 2mm 0;
  break-after: avoid;
}}

.q-num {{
  display: inline-block;
  font-size: 7.8pt;
  font-weight: 600;
  letter-spacing: 0.1em;
  color: #FFFFFF;
  background: #A8823A;
  padding: 0.5mm 2mm;
  border-radius: 1mm;
  margin-right: 2.2mm;
  vertical-align: 1pt;
}}

h2.q-title {{
  display: inline;
  font-size: 12.1pt;
  font-weight: 600;
  line-height: 1.24;
  color: #6E2C10;
  margin: 0;
  hyphens: none;
}}

.qa-block p {{
  margin: 0 0 2mm 0;
  text-align: left;
  orphans: 3;
  widows: 3;
}}

.qa-block ul {{
  margin: 0.8mm 0 2.2mm 0;
  padding-left: 4.5mm;
  list-style: none;
}}

.qa-block li {{
  position: relative;
  margin-bottom: 1.1mm;
  font-size: 9.5pt;
  line-height: 1.38;
  text-align: left;
}}

.qa-block li::before {{
  content: "•";
  color: #A8823A;
  font-size: 8.5pt;
  position: absolute;
  left: -3.4mm;
  top: 0;
}}

.quote-inline {{
  margin: 1.8mm 0 2.2mm 0;
  padding: 1.8mm 3.2mm;
  border-left: 1.6pt solid #D9C08A;
  background: #FFFDFA;
  font-size: 9pt;
  line-height: 1.36;
  font-style: italic;
  color: #2C2621;
  break-inside: avoid;
}}

.quote-inline span.cite {{
  display: block;
  font-size: 7.6pt;
  font-style: normal;
  color: #6E2C10;
  text-align: right;
  margin-top: 0.7mm;
}}

.proj-box {{
  margin: 2mm 0 2.4mm 0;
  padding: 2.2mm 3.4mm;
  background: #FAF6EE;
  border: 0.5pt dashed #A8823A;
  border-left: 2pt solid #A8823A;
  font-size: 9.1pt;
  line-height: 1.38;
  color: #2C2621;
  break-inside: avoid;
}}

.proj-label {{
  font-size: 7pt;
  font-weight: 600;
  letter-spacing: 0.13em;
  text-transform: uppercase;
  color: #7A5C3E;
  margin: 0 0 1mm 0;
}}

.sub-label {{
  font-size: 7.4pt;
  font-weight: 600;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: #6E2C10;
  margin: 2.6mm 0 1mm 0;
  padding-bottom: 0.6mm;
  border-bottom: 0.3pt solid #D9C08A;
  break-after: avoid;
}}

.honesty-note {{
  margin: 2mm 0 2.4mm 0;
  padding: 1.8mm 3mm;
  background: #F4EFE4;
  border-left: 1.6pt solid #5E5650;
  font-size: 8.4pt;
  line-height: 1.35;
  color: #3A322C;
  break-inside: avoid;
}}

p.takeaway {{
  margin: 2mm 0 0 0;
  padding: 1.7mm 3mm;
  background: #F6EFE2;
  border-left: 2pt solid #6E2C10;
  font-size: 9.1pt;
  line-height: 1.35;
  color: #1E1A17;
  break-inside: avoid;
}}

p.takeaway strong {{
  color: #6E2C10;
  font-weight: 600;
}}

/* Diagrams */
figure.svg-fig {{
  margin: 2.2mm 0 2.6mm 0;
  padding: 1.5mm 1.8mm 1.3mm 1.8mm;
  border: 0.45pt solid #D9C08A;
  background: #FFFDFA;
  break-inside: avoid;
}}

figure.svg-fig svg {{
  display: block;
  width: 100%;
  height: auto;
  max-height: 60mm;
}}

figure.svg-fig figcaption {{
  font-size: 7.8pt;
  font-style: italic;
  color: #5E5650;
  text-align: center;
  margin-top: 1.1mm;
  line-height: 1.28;
}}

figure.svg-fig figcaption strong {{
  font-style: normal;
  font-weight: 600;
  color: #6E2C10;
}}

a {{
  color: #6E2C10;
  text-decoration: none;
  border-bottom: 0.25pt solid #D9C08A;
}}

.footer-note {{
  margin-top: 5mm;
  padding-top: 3mm;
  border-top: 0.6pt solid #A8823A;
  font-size: 8.2pt;
  line-height: 1.42;
  color: #5E5650;
  break-inside: avoid;
}}
"""


def build_html() -> str:
    fig1 = load_svg("fig1_brahmanda_14_lokas.svg")
    fig2 = load_svg("fig2_tres_escalas.svg")
    fig4 = load_svg("fig4_himalayas_dos_escalas.svg")
    fig5 = load_svg("fig5_kala_cakra_marcos.svg")
    fig6 = load_svg("fig6_australia_akarsana.svg")
    fig7 = load_svg("fig7_torre_densidades.svg")
    fig8 = load_svg("fig8_prabhupada_acintya.svg")

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <title>Cosmología del Śrīmad-Bhāgavatam · Preguntas y respuestas</title>
  <style>{build_css()}</style>
</head>
<body>

<header class="title-banner">
  <div class="banner-medallion">
    <img src="{img_uri('cover.jpg')}" alt="Ilustración de Bhū-maṇḍala">
  </div>
  <div class="banner-kicker">Edición sencilla · Preguntas y respuestas</div>
  <h1 class="banner-title">Cosmología del Śrīmad-Bhāgavatam</h1>
  <p class="banner-subtitle">Doce preguntas progresivas con diagramas a color</p>
  <p class="banner-intro">Guía directa y fácil de leer, en el orden natural en que surgen las dudas: desde los dos Himalayas y los catorce planos hasta la rotación, los polos, la gravedad, la densidad y la postura documentada de Śrīla Prabhupāda.</p>
</header>

<!-- Q1 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">01</span><h2 class="q-title">¿Qué relación tienen los Himalayas del <em>Bhāgavata Purāṇa</em> con los Himalayas de la frontera de la India?</h2></div>
  <p>En el <em>Śrīmad-Bhāgavatam</em> (Canto 5), no son dos lugares ajenos, sino <strong>dos escalas (una cósmica/sutil y otra terrestre/visible) de la misma frontera geográfica sagrada</strong>.</p>
  <ul>
    <li><strong>Contraste de tamaño:</strong> en SB 5.16.9, las tres cordilleras al sur de Ilāvṛta-varṣa (<em>Niṣadha, Hemakūṭa e Himālaya</em>) miden <strong>10.000 <em>yojanas</em></strong> (~129.000 km / ~80.000 millas de altura, unas diez veces el diámetro de la Tierra). Los Himalayas físicos miden unos <strong>2.400 km de largo</strong> y <strong>8,85 km</strong> de altura máxima (Everest).</li>
    <li><strong>Tres puentes directos en el texto:</strong> (1) la rama <em>Alakanandā</em> del Ganges desciende desde Meru sobre Hemakūṭa e Himakūṭa, cruza Bhārata-varṣa y desemboca en el océano salado al sur, que Śrīla Prabhupāda identifica con <strong>Gaṅgā-sāgara</strong> y <strong>Prayāga</strong> (SB 5.17.9); (2) dentro del mismo Bhārata-varṣa aparecen montañas y ríos reales: <strong>Govardhana, Vindhya, Sahya, Citrakūṭa, Yamunā, Godāvarī, Narmadā, Kāverī, Sarayū, Brahmaputra y Sindhu</strong> (SB 5.19.16–18); (3) en SB 5.4.9, Prabhupāda señala que hoy el nombre se aplica a la franja que va desde los Himalayas hasta el cabo Comorín.</li>
    <li><strong>Dos claves para entender la diferencia:</strong> primero, la <strong>percepción multidimensional</strong> (SB 5.16.10): en <em>Kali-yuga</em> solo captamos la franja física local, mientras los demás <em>varṣas</em> operan en niveles más sutiles. Segundo, la <strong>proyección entre escalas</strong> (cosmología purāṇica, Sadāpūta dāsa / Richard L. Thompson): los Himalayas indios, con sitios como Badarikāśrama, Gaṅgotrī y Kailāsa, son la contraparte visible y el umbral sagrado de la barrera cósmica.</li>
  </ul>
  <div class="quote-inline">«Las dimensiones que se han dado en estos versos, como 10 000 y 100 000 <em>yojanas,</em> deben considerarse correctas, pues proceden de Śukadeva Gosvāmī. Con nuestro conocimiento experimental no podemos certificar ni desmentir las afirmaciones del <em>Śrīmad-Bhāgavatam.</em> Simplemente debemos escuchar esas afirmaciones de labios de las autoridades.»<span class="cite">SB 5.16.10, significado · vedabase.cc/es/sb/5/16/10/</span></div>
  <figure class="svg-fig">
    {fig4}
    <figcaption><strong>Diagrama 1.</strong> Conexión entre el Himālaya cósmico y los Himalayas terrestres a través del curso del Ganges (<em>Alakanandā</em>).</figcaption>
  </figure>
  <p class="takeaway"><strong>En una frase:</strong> los Himalayas de la frontera india son la manifestación terrestre y visible del mismo <em>Himālaya</em> que el <em>Bhāgavatam</em> describe en escala cósmica.</p>
</section>

<!-- Q2 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">02</span><h2 class="q-title">En resumen, ¿qué dice el <em>Bhāgavatam</em> sobre dónde vivimos y los distintos planos del universo?</h2></div>
  <p>El universo material (<em>brahmāṇḍa</em>) no se describe solo como espacio vacío con rocas aisladas, sino como una <strong>jerarquía de catorce planos (<em>lokas</em>)</strong> ordenados según conciencia, karma y tipo de cuerpo:</p>
  <ul>
    <li><strong>7 planos superiores:</strong> <em>Satyaloka</em> (Brahmaloka), <em>Tapoloka</em>, <em>Janaloka</em> y <em>Maharloka</em> (no se destruyen durante la noche de Brahmā); <em>Svarloka</em> (planetas celestiales de los semidioses); <em>Bhuvarloka</em> (Sol, Luna, estrellas y seres sutiles como <em>siddhas, cāraṇas y yakṣas</em>); y <em>Bhūrloka</em> (Bhū-maṇḍala, el plano medio).</li>
    <li><strong>7 planos inferiores (<em>bila-svarga</em>, SB 5.24.7):</strong> <em>Atala, Vitala, Sutala, Talātala, Mahātala, Rasātala y Pātāla</em>, separados por 10.000 <em>yojanas</em> cada uno (70.000 <em>yojanas</em> total). No son infiernos, sino «cielos subterráneos» opulentos iluminados por joyas, habitados por <em>asuras</em> y <em>nāgas</em>.</li>
    <li><strong>Debajo de Pātāla:</strong> los planetas infernales (<em>Naraka</em>, cap. 26) y, 30.000 <em>yojanas</em> debajo de Pātāla, Ananta Śeṣa sobre el Océano Garbhodaka.</li>
    <li><strong>Dónde estamos nosotros:</strong> Bhū-maṇḍala → <strong>Jambūdvīpa</strong> (isla central con el monte dorado Sumeru en <em>Ilāvṛta-varṣa</em>) → <strong>Bhārata-varṣa</strong> (extremo sur). Los otros ocho <em>varṣas</em> son <em>bhoga-bhūmi</em> («cielos terrenales» de disfrute); solo Bhārata-varṣa es <em>karma-kṣetra</em>, donde la vida breve permite practicar <em>bhakti</em> y salir del ciclo de nacimientos (SB 5.19.21).</li>
    <li><strong>Fuera del universo:</strong> tras sus siete cubiertas están el Océano Causal (<em>Kāraṇodaka</em>), la luz del <em>Brahmajyoti</em> y el mundo espiritual eterno (<em>Vaikuṇṭha</em> y <em>Goloka Vṛndāvana</em>).</li>
  </ul>
  <figure class="svg-fig">
    {fig1}
    <figcaption><strong>Diagrama 2.</strong> Los catorce planos dentro del huevo cósmico (<em>brahmāṇḍa</em>), de Satyaloka al Océano Garbhodaka.</figcaption>
  </figure>
  <p class="takeaway"><strong>En una frase:</strong> vivimos en Bhārata-varṣa, el único plano medio donde la mezcla de placer y dificultad impulsa la práctica devocional que incluso los semidioses desean.</p>
</section>

<!-- Q3 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">03</span><h2 class="q-title">Ese <em>Bhū-maṇḍala</em>, ¿es redondo, esférico o plano?</h2></div>
  <p><strong>Bhū-maṇḍala es redondo y plano</strong>: un disco circular horizontal (no una esfera) que atraviesa por la mitad un universo esférico. La clave está en no mezclar tres escalas distintas:</p>
  <ul>
    <li><strong>Brahmāṇḍa (el universo):</strong> es una <strong>esfera</strong> de 500 millones de <em>yojanas</em> de diámetro interior.</li>
    <li><strong>Bhū-maṇḍala (<em>maṇḍala</em> = círculo/disco):</strong> es un <strong>disco horizontal plano</strong> en forma de loto con siete islas concéntricas y siete océanos (agua salada, jugo de caña, licor, <em>ghee</em>, leche, yogur y agua dulce), una tierra dorada brillante (SB 5.20.35) y la cordillera exterior Lokāloka a 125 millones de <em>yojanas</em> de Sumeru (SB 5.20.38). Śrīla Viśvanātha Cakravartī Ṭhākura calcula un margen libre de 17 <em>lakhs</em> (1,7 M <em>yojanas</em>) en cada borde dentro del huevo cósmico. (Nota numérica: SB 5.16.5 dice «un millón de <em>yojanas</em>» para Jambūdvīpa y SB 5.20.2 da 100.000 <em>yojanas</em>, la medida estándar purāṇica.)</li>
    <li><strong>Bhū-gola (<em>gola</em> = esfera/globo):</strong> nuestra <strong>Tierra física</strong> dentro de Bhārata-varṣa es esférica, tal como la describen el <em>Sūrya-siddhānta</em> (cap. 12) y la geodesia moderna.</li>
  </ul>
  <figure class="svg-fig">
    {fig2}
    <figcaption><strong>Diagrama 3.</strong> Las tres escalas: esfera universal (<em>brahmāṇḍa</em>), disco plano (<em>Bhū-maṇḍala</em>) y planeta esférico (<em>bhū-gola</em>).</figcaption>
  </figure>
  <p class="takeaway"><strong>En una frase:</strong> universo esférico, disco plano central (Bhū-maṇḍala) y dentro de su región sur, nuestro planeta esférico (bhū-gola).</p>
</section>

<!-- Q4 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">04</span><h2 class="q-title">La NASA dice que la Tierra gira a miles de km/h; ¿qué dice el <em>Bhāgavatam</em> sobre el giro, la gravedad y la densidad?</h2></div>
  <p>La respuesta tiene dos partes muy claras:</p>
  <ul>
    <li><strong>Sobre el giro:</strong> en el Canto 5, <strong>Bhū-maṇḍala permanece fijo</strong> (sostenido por Ananta Śeṣa, SB 5.25.2) y el pivote inmóvil es <strong>Dhruvaloka</strong> (la Estrella Polar, SB 5.23.2). Quienes giran a velocidades inmensas son el Sol (3.400.800 <em>yojanas</em> cada 48 minutos sobre Mānasottara, SB 5.21.12), la Luna, los planetas y las estrellas, arrastrados por el tiempo (<em>kāla-cakra</em>).</li>
    <li><strong>Sobre gravedad y densidad:</strong> el <em>Bhāgavatam</em> no atribuye la cohesión cósmica ni a una gravedad impersonal ciega ni a la tesis moderna de «solo densidad». En SB 5.23.3 explica que los astros flotan impulsados por el aire (<em>vāyu</em>), <em>kāla</em> y karma, como nubes cargadas de agua, grandes águilas <em>śyena</em> o aviones Boeing, bajo la energía personal de Kṛṣṇa (BG 15.13).</li>
  </ul>
  <div class="quote-inline">«Yo entro en cada planeta y mediante Mi energía ellos permanecen en órbita. Yo Me convierto en la luna y de tal modo proveo el jugo vital a todos los vegetales.»<span class="cite">Bhagavad-gītā Tal Como Es 15.13 · vedabase.cc/es/bg/15/13/</span></div>
  <p class="takeaway"><strong>En una frase:</strong> el Canto 5 describe un plano fijo con el cielo girando en torno a Dhruvaloka, sostenido por <em>vāyu</em> y la energía personal de Kṛṣṇa.</p>
</section>

<!-- Q5 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">05</span><h2 class="q-title">Aunque las luminarias giran alrededor de la Tierra, ¿puede tener la Tierra una rotación?</h2></div>
  <p>Por pura geometría, <strong>no pueden producirse dos giros diarios de 24 horas independientes</strong>: si el Sol ya diera una vuelta diaria y además la Tierra rotara otra vuelta diaria sobre su eje, los movimientos se sumarían (días de 12 horas) o se cancelarían (un lado siempre de día y otro siempre de noche).</p>
  <p>Dentro de la propia astronomía india clásica (<em>Jyotiṣa</em>) hubo dos modos de describir ese mismo giro relativo: la línea mayoritaria (<em>Sūrya-siddhānta</em>, Bhāskarācārya) deja la Tierra esférica quieta y mueve el cielo por el viento cósmico (<em>pravaha-vāyu</em>); mientras <strong>Āryabhaṭa</strong> (siglo V d. C., <em>Āryabhaṭīya</em>) ya propuso que la Tierra rota sobre su eje, como quien avanza en un barco y ve retroceder los árboles fijos de la orilla.</p>
  <figure class="svg-fig">
    {fig5}
    <figcaption><strong>Diagrama 4.</strong> Dos marcos de referencia (geocéntrico e inercial) para el mismo giro relativo diario y el ángulo de ~23,5°.</figcaption>
  </figure>
  <p class="takeaway"><strong>En una frase:</strong> no giran ambos a la vez cada 24 horas; suelo fijo con cielo girando o Tierra rotando son dos marcos para el mismo movimiento relativo.</p>
</section>

<!-- Q6 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">06</span><h2 class="q-title">¿No pueden coexistir las dos cosas? ¿No hay algún movimiento ínfimo de la Tierra?</h2></div>
  <p><strong>Sí pueden coexistir</strong> si uno es el ciclo diario de 24 horas y el otro es muchísimo más lento o ínfimo:</p>
  <ul>
    <li><strong>Precesión de los equinoccios (<em>ayana-calana</em>):</strong> bamboleo lentísimo del eje que tarda ~<strong>25.772 años</strong> (~50″ de arco al año; ~1° en toda una vida humana). Es el origen del <em>ayanāṁśa</em> usado en astrología védica sideral.</li>
    <li><strong>Nutación y oscilación de Chandler:</strong> micro-oscilaciones del eje de unos pocos metros en la superficie terrestre.</li>
    <li><strong>Deriva continental:</strong> desplazamientos de pocos centímetros por año.</li>
  </ul>
  <p>La física moderna asigna los <strong>15° por hora</strong> del ciclo diario a la Tierra (y no solo a un movimiento ínfimo) por mediciones realizadas sobre el propio suelo sin mirar las estrellas: el <strong>péndulo de Foucault</strong>, los <strong>giroscopios láser</strong> y el <strong>efecto Coriolis</strong> (giro opuesto de los huracanes en cada hemisferio).</p>
  <p class="takeaway"><strong>En una frase:</strong> un movimiento terrestre muy lento sí existe y es compatible (<em>ayana-calana</em>); la diferencia entre marcos está en a quién se asignan los 15°/hora.</p>
</section>

<!-- Q7 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">07</span><h2 class="q-title">¿Flota la Tierra cerca del agua cósmica? ¿Ananta Śeṣa sostiene a <em>Bhū-maṇḍala</em> directamente? ¿Por qué existen los polos?</h2></div>
  <ul>
    <li><strong>Dos aguas muy distintas:</strong> el océano salado <em>Lavaṇodadhi</em> rodea Jambūdvīpa en el plano medio (SB 5.20.2). El <strong>Océano Garbhodaka</strong> está <strong>100.000 <em>yojanas</em> abajo</strong> (7 planos subterráneos × 10.000 <em>yojanas</em> = 70.000 hasta Pātāla + 30.000 hasta Ananta Śeṣa, SB 5.24.7 y 5.25.1).</li>
    <li><strong>Cómo sostiene Ananta Śeṣa:</strong> dice ambas cosas porque Su sostén es la energía <em>Saṅkarṣaṇa</em>, no una columna mecánica. Todo <em>kṣiti-maṇḍalam</em> descansa sobre una de Sus miles de capuchas como una semilla de mostaza blanca (SB 5.25.2).</li>
    <li><strong>Por qué existen los polos:</strong> es falso que nunca reciban sol. Tanto el Polo Norte como el Sur tienen <strong>seis meses seguidos de luz solar</strong> y <strong>seis de noche</strong>. Son helados porque el Sol gira muy bajo, casi rasante al horizonte, calentando poco. La causa es la inclinación relativa de ~23,5° en el ciclo anual <em>uttarāyaṇa</em> / <em>dakṣiṇāyana</em> (SB 5.21.4), que da lugar al día y la noche de seis meses de los semidioses.</li>
  </ul>
  <p class="takeaway"><strong>En una frase:</strong> Ananta Śeṣa sostiene todo energéticamente sobre el Océano Garbhodaka (no <em>Lavaṇodadhi</em>), y los polos tienen seis meses de sol oblicuo por la inclinación de ~23,5°.</p>
</section>

<!-- Q8 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">08</span><h2 class="q-title">¿Está inclinada <em>bhū-gola</em>? ¿Qué forma exacta tiene?</h2></div>
  <p>En sánscrito, <em>gola</em> significa esfera o globo. En SB 5.20.38 se usa a escala cósmica para la esfera ligada a Bhū-maṇḍala; en el <em>Sūrya-siddhānta</em> (cap. 12, <em>Bhūgolādhyāya</em>) designa directamente a <strong>nuestro planeta esférico</strong>.</p>
  <p>Según la geodesia actual, es un <strong>esferoide oblato</strong>: el radio ecuatorial (~6.378 km) supera al polar (~6.357 km) en 21 km, apenas un <strong>0,33 %</strong> (imperceptible a simple vista desde el espacio).</p>
  <p>En cuanto a la inclinación, el ángulo relativo entre el ecuador terrestre y el recorrido anual del Sol es siempre <strong>~23,5°</strong>. En el <em>Bhāgavatam</em> y el <em>Sūrya-siddhānta</em> el eje se pone vertical y se inclina la órbita solar (24° en tablas clásicas); en astronomía moderna se pone horizontal la eclíptica y el eje terrestre aparece inclinado <strong>23,44°</strong>.</p>
  <p class="takeaway"><strong>En una frase:</strong> <em>bhū-gola</em> es casi una esfera perfecta (0,33 % de achatamiento) y los ~23,5° son el mismo ángulo visto desde dos referencias distintas.</p>
</section>

<!-- Q9 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">09</span><h2 class="q-title">Si la «ley de la gravedad» no existe como ley ciega, ¿cómo no se caen en Australia?</h2></div>
  <p>Siglos antes de Newton, el astrónomo indio <strong>Bhāskarācārya</strong> (<em>Siddhānta-śiromaṇi</em>, siglo XII) explicó que sobre una esfera rodeada de espacio no existe un «abajo» cósmico exterior al que caerse. <strong>«Abajo» es siempre hacia el centro de la Tierra</strong>, y «arriba» hacia el cielo abierto, gracias a una potencia de atracción llamada <strong><em>ākarṣaṇa-śakti</em></strong>.</p>
  <p>Cuando Śrīla Prabhupāda critica «la ley de la gravedad» en SB 5.23.3, no niega que una piedra caiga al suelo en Sídney; rechaza atribuir el orden cósmico a una ley impersonal ciega separada de Kṛṣṇa.</p>
  <figure class="svg-fig">
    {fig6}
    <figcaption><strong>Diagrama 5.</strong> En cualquier punto de la esfera (España, India o Australia), «abajo» apunta hacia el centro por <em>ākarṣaṇa-śakti</em>.</figcaption>
  </figure>
  <p class="takeaway"><strong>En una frase:</strong> en Australia nadie está boca abajo porque en una esfera «abajo» apunta siempre hacia el centro terrestre (<em>ākarṣaṇa-śakti</em>).</p>
</section>

<!-- Q10 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">10</span><h2 class="q-title">Los terraplanistas hablan de densidad (la mandarina en el agua, las mariposas...): ¿a qué se refieren? ¿Es eso <em>ākarṣaṇa-śakti</em>?</h2></div>
  <ul>
    <li><strong>La mandarina:</strong> con cáscara flota porque la piel porosa retiene aire y resulta menos densa que el agua; pelada se hunde. Con eso sostienen que no existe gravedad, solo densidad. El fallo es simple: <strong>la densidad (g/cm³) no tiene dirección</strong>. Para que el agua empuje hacia arriba lo menos denso (principio de Arquímedes), hace falta primero una fuerza que tire hacia abajo.</li>
    <li><strong>Las mariposas:</strong> argumentan que una fuerza capaz de retener océanos aplastaría a una mariposa. Pero la atracción depende de la masa de cada objeto: sobre un océano es enorme; sobre una mariposa de medio gramo equivale a medio gramo, que sus alas vencen empujando el aire (el mismo principio de las aves citado en SB 5.23.3).</li>
    <li><strong>¿Es eso <em>ākarṣaṇa-śakti</em>?</strong> <strong>No, es lo opuesto.</strong> <em>Ākarṣaṇa</em> significa «atracción» (la misma raíz que <em>Saṅkarṣaṇa</em> y <em>Kṛṣṇa</em>) hacia el centro terrestre: el término clásico para la gravedad, no para la flotabilidad.</li>
  </ul>
  <p class="takeaway"><strong>En una frase:</strong> la flotabilidad depende de una fuerza hacia abajo; <em>ākarṣaṇa-śakti</em> es justamente esa atracción, no la teoría de «solo densidad».</p>
</section>

<!-- Q11 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">11</span><h2 class="q-title">¿Qué pasa con el experimento del vaso con capas de diferente densidad?</h2></div>
  <p>En la torre de densidades (miel, jabón líquido, agua, aceite y alcohol, con un tornillo, una uva, un tapón y un corcho), cada elemento reposa en su capa. La pregunta decisiva es sencilla: <strong>¿por qué la miel se va al fondo del vaso y no hacia una pared lateral ni arriba?</strong></p>
  <p>Porque una fuerza descendente tira de todos los líquidos a la vez: como 1 cm³ de miel pesa más que 1 cm³ de aceite, la miel desplaza al aceite hacia arriba. Dos pruebas directas lo confirman: en una <strong>centrifugadora horizontal</strong> la miel viaja <strong>hacia el borde exterior</strong>; y en <strong>caída libre</strong> (vuelo parabólico u órbita) los líquidos conservan su misma densidad pero <strong>dejan de separarse en capas verticales</strong> y flotan en esferas.</p>
  <figure class="svg-fig">
    {fig7}
    <figcaption><strong>Diagrama 6.</strong> Misma torre de densidades bajo atracción vertical, centrifugadora horizontal y caída libre.</figcaption>
  </figure>
  <p class="takeaway"><strong>En una frase:</strong> la densidad decide el orden en la fila; la atracción (gravedad o <em>ākarṣaṇa-śakti</em>) decide hacia dónde apunta la fila.</p>
</section>

<!-- Q12 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">12</span><h2 class="q-title">En última instancia, ¿cuál era la postura de Śrīla Prabhupāda sobre si la Tierra es plana o redonda?</h2></div>

  <div class="proj-box">
    <div class="proj-label">Proyección ilustrativa · No es una cita textual (las citas documentadas figuran abajo)</div>
    <p style="margin:0;font-style:italic;">«¡Fíjate! Los científicos modernos cambian de teoría todos los días: primero dicen que el mundo es plano, luego dicen que es redondo como una pelota y mañana dirán otra cosa. ¿Por qué deberíamos depender de los sentidos defectuosos de estos bribones? En el Quinto Canto del <em>Śrīmad-Bhāgavatam</em>, el universo no se describe como una bola flotando en el espacio vacío, sino como Bhū-maṇḍala, con forma de inmenso disco o flor de loto de cuatro mil millones de millas de diámetro. La Tierra donde vivimos es solo una pequeña parte de Jambūdvīpa. Por eso no aceptamos la propaganda materialista de la NASA ni de los teóricos del globo; aceptamos la descripción autoritativa dada por Śukadeva Gosvāmī y Śrīla Viśvanātha Cakravartī Ṭhākura. Es <em>acintya</em>, inconcebible para diminutos cerebros humanos.»</p>
  </div>

  <div class="sub-label">Principio central y razonamiento</div>
  <p>La postura de Śrīla Prabhupāda sobre la forma de la Tierra no cabe sin forzamiento en la falsa dicotomía moderna «Tierra plana frente a globo». Se atuvo estrictamente a la cosmología védica del Quinto Canto del <em>Śrīmad-Bhāgavatam</em>, que describe el universo mediante <strong>Bhū-maṇḍala</strong>: un vasto sistema planetario escalonado en forma de disco de 500 millones de <em>yojanas</em> (cuatro mil millones de millas) de diámetro, con océanos e islas concéntricas (como Jambūdvīpa) alrededor del monte Sumeru (SB 5.20.38).</p>
  <p>Prabhupāda rechazó tanto la ciencia materialista occidental (que presenta un globo pequeño girando aislado en el vacío) como el sentimentalismo. Señaló con frecuencia que los científicos modernos cambian de opinión constantemente y no son fiables (<em>770705dcvrn</em>). Cuando sus discípulos intentaron aplicar una etiqueta simplista de «Tierra plana» o «globo» a la geografía védica, explicó que la creación universal es <strong><em>acintya</em></strong> (inconcebible) para los sentidos mortales y debe comprenderse mediante <em>śāstra</em> (autoridad escritural) y no mediante empirismo mundano. Aunque el <em>Bhāgavatam</em> caracteriza Bhū-maṇḍala como una extensión circular en forma de disco y no como un globo flotando en torno al Sol, la insistencia principal de Prabhupāda fue rechazar la cosmografía materialista moderna a favor de la ciencia consciente de Kṛṣṇa.</p>

  <div class="sub-label">Lo que Śrīla Prabhupāda enseñó directamente (citas documentadas)</div>
  <div class="quote-inline">«Antes tenían la impresión de que el mundo es plano. Y ahora dicen que es redondo. Así que, ¿qué dirán dentro de unos pocos años?»<span class="cite">Conversación en Vṛndāvana, 5 de julio de 1977 (trad. fiel) · <a href="https://vedabase.cc/transcripts/770705dcvrn/">770705dcvrn</a></span></div>
  <div class="quote-inline">Śrīla Prabhupāda: «Todo lo que habéis concebido está equivocado.»<br>Bhakti-prema: «Sí. Muy buen punto.»<br>Śrīla Prabhupāda: «Sí. Por lo tanto, inconcebible.»<span class="cite">Conversación en Vṛndāvana, 5 de julio de 1977 (trad. fiel) · <a href="https://vedabase.cc/transcripts/770705dcvrn/">770705dcvrn</a></span></div>
  <div class="quote-inline">«Sabios eruditos libres del error, la ilusión y la tendencia a engañar, han descrito de este modo los sistemas planetarios, indicando sus respectivas características, medidas y posición. Después de mucha reflexión, su conclusión ha sido que la distancia entre Sumeru y la montaña Lokāloka es un cuarto del diámetro del universo, o, en otras palabras, 125 000 000 yojanas [mil seiscientos millones de kilómetros].»<span class="cite">SB 5.20.38 · <a href="https://vedabase.cc/es/sb/5/20/38/">vedabase.cc/es/sb/5/20/38/</a></span></div>
  <div class="quote-inline">«En este verso se explica que el sistema planetario conocido como Bhū-maṇḍala se extiende hasta los límites alcanzados por la luz del Sol. Según la ciencia moderna, la luz del Sol llega a la Tierra desde una distancia de 150 000 000 de kilómetros. Ateniéndonos a esa información actual, esos 150 000 000 de kilómetros pueden considerarse el radio de Bhū-maṇḍala.»<span class="cite">SB 5.16.1, significado · <a href="https://vedabase.cc/es/sb/5/16/1/">vedabase.cc/es/sb/5/16/1/</a></span></div>

  <div class="honesty-note"><strong>Nota de alcance y honestidad:</strong> únicamente las citas con referencia representan palabras y significados documentados de Śrīla Prabhupāda (1944–1977). El recuadro inicial es una proyección ilustrativa de su ánimo y voz característicos. Cómo debían modelar Bhū-maṇḍala los artistas, eruditos y científicos de ISKCON se convirtió en un tema central en los últimos meses de su <em>līlā</em> manifiesto en 1977, cuando instó a sus discípulos a estudiar el Quinto Canto con cuidado y a reconocer los límites de la percepción humana ante la autoridad suprema del <em>Bhāgavatam</em>.</div>

  <figure class="svg-fig">
    {fig8}
    <figcaption><strong>Diagrama 7.</strong> Contraste entre el debate polarizado moderno y el método de Śrīla Prabhupāda (<em>śāstra</em>, <em>Bhū-maṇḍala</em> y <em>acintya</em>).</figcaption>
  </figure>
  <p class="takeaway"><strong>En una frase:</strong> más allá de etiquetas simplistas, Śrīla Prabhupāda puso la autoridad de Śukadeva Gosvāmī y el principio de <em>acintya</em> por encima de teorías científicas cambiantes.</p>
</section>

<footer class="footer-note">
  <strong>Fuentes verificadas:</strong> todas las citas escriturales proceden literalmente de las ediciones en español en <a href="https://vedabase.cc/es/">vedabase.cc/es</a> (<em>BG 15.13; SB 3.13.34; SB 5.4.9, 5.16.1, 5.16.4–5, 5.16.7, 5.16.9–10, 5.17.9, 5.19.16–21, 5.20.2, 5.20.35, 5.20.38, 5.21.4, 5.21.8–9, 5.21.12, 5.22.2, 5.23.2–3, 5.24.7, 5.25.1–2</em>) y de la transcripción íntegra en <a href="https://vedabase.cc/transcripts/770705dcvrn/">vedabase.cc/transcripts/770705dcvrn/</a>. Composición en EB Garamond.
</footer>

</body>
</html>
"""


def main():
    html = build_html()
    HTML_OUT.write_text(html, encoding="utf-8")
    print(f"Wrote {HTML_OUT} ({len(html):,} chars)")

    cleaned = re.sub(r"<svg.*?</svg>", "", html, flags=re.S)
    em_hits = [ln for ln in cleaned.splitlines() if "—" in ln]
    print(f"EM_DASHES_OUTSIDE_QUOTES: {len(em_hits)}")
    bad_glyphs = [g for g in ("✦", "♦") if g in cleaned]
    print(f"MISSING_GLYPH_HITS: {bad_glyphs}")

    banned = [
        "cabe destacar", "es importante señalar", "en definitiva", "a fin de cuentas",
        "no se trata solo de", "sumérgete", "adéntrate", "tapiz", "vertiginoso",
        "fascinante", "asombroso", "sin fisuras", "vanguardia", "sinergia",
    ]
    low = cleaned.lower()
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
