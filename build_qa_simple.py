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

.qa-block ul > li {{
  position: relative;
  margin-bottom: 1.1mm;
  font-size: 9.5pt;
  line-height: 1.38;
  text-align: left;
}}

.qa-block ul > li::before {{
  content: "•";
  color: #A8823A;
  font-size: 8.5pt;
  position: absolute;
  left: -3.4mm;
  top: 0;
}}

.qa-block ol {{
  margin: 0.8mm 0 2.2mm 0;
  padding-left: 5mm;
}}

.qa-block ol > li {{
  margin-bottom: 1.1mm;
  font-size: 9.3pt;
  line-height: 1.36;
  text-align: left;
}}

.qa-block ol > li::marker {{
  color: #6E2C10;
  font-weight: 600;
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

table.mini-tbl {{
  width: 100%;
  border-collapse: collapse;
  margin: 2mm 0 2.4mm 0;
  font-size: 7.7pt;
  line-height: 1.28;
  hyphens: none;
}}
table.mini-tbl thead {{
  display: table-header-group;
}}
table.mini-tbl th {{
  background: #FAF6EE;
  color: #6E2C10;
  font-weight: 600;
  text-align: left;
  padding: 1.3mm 1.8mm;
  border-top: 0.7pt solid #A8823A;
  border-bottom: 0.6pt solid #A8823A;
}}
table.mini-tbl td {{
  padding: 1.15mm 1.8mm;
  border-bottom: 0.3pt solid #E3D6BC;
  vertical-align: top;
}}
table.mini-tbl tr {{
  break-inside: avoid;
  page-break-inside: avoid;
}}
"""


def build_html() -> str:
    fig1 = load_svg("fig1_brahmanda_14_lokas.svg")
    fig2 = load_svg("fig2_tres_escalas.svg")
    fig3 = load_svg("fig3_jambudvipa_mapa.svg")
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
  <p class="banner-subtitle">Veinte preguntas progresivas con diagramas a color</p>
  <p class="banner-intro">Guía directa y fácil de leer, en el orden natural en que surgen las dudas: desde los dos Himalayas, los catorce planos, la rotación, la gravedad y la postura de Śrīla Prabhupāda hasta el imperio de los Pāṇḍavas en Jambūdvīpa, el magnetismo de la brújula, Dhruvaloka y el análisis de <em>Sailing to Jambūdvīpa</em>.</p>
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

<!-- Q13 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">13</span><h2 class="q-title">¿Qué dominaban exactamente los Pāṇḍavas y Mahārāja Parīkṣit? ¿<em>Bhū-gola</em>, <em>Jambūdvīpa</em> o las siete islas?</h2></div>
  <p>El <em>Śrīmad-Bhāgavatam</em> distingue dos escalas de soberanía: <strong>Mahārāja Priyavrata</strong> (en una era muy anterior) creó y gobernó las <strong>siete islas</strong> (<em>sapta-dvīpa</em>) de todo Bhū-maṇḍala, repartiendo cada una a uno de sus siete hijos (SB 5.1.31–33). Al final de Dvāpara-yuga, <strong>Mahārāja Yudhiṣṭhira</strong>, los Pāṇḍavas y <strong>Mahārāja Parīkṣit</strong> ejercieron la soberanía directa sobre <strong>Jambūdvīpa</strong> y sus <em>varṣas</em>.</p>
  <div class="quote-inline">«Incluso hasta los planetas celestiales llegaron las noticias acerca de las posesiones mundanas de Mahārāja Yudhiṣṭhira, los sacrificios mediante los cuales llegaría a un mejor destino, su reina, sus leales hermanos, sus extensas tierras, su soberanía en el planeta Tierra, y su fama, etc.»<span class="cite">SB 1.12.5 · <a href="https://vedabase.cc/es/sb/1/12/5/">vedabase.cc/es/sb/1/12/5/</a></span></div>
  <div class="quote-inline">«Entonces Mahārāja Parīkṣit conquistó todas las partes del planeta terrenal —Bhadrāśva, Ketumāla, Bharata, la porción septentrional de Kurujāṅgala, Kimpuruṣa, etc.— y exigió tributos a sus respectivos gobernantes.»<span class="cite">SB 1.16.12 · <a href="https://vedabase.cc/es/sb/1/16/12/">vedabase.cc/es/sb/1/16/12/</a></span></div>
  <div class="sub-label">Los nueve <em>varṣas</em> de Jambūdvīpa y sus ocho cordilleras (SB 5.16.6–10, 5.17–19)</div>
  <p>Jambūdvīpa mide 100.000 <em>yojanas</em> de diámetro (~1.300.000 km; SB 5.1.33, 5.16.7). En su centro (Ilāvṛta-varṣa) se alza el monte dorado <strong>Sumeru</strong> (100.000 <em>yojanas</em> de alto, 16.000 bajo tierra y 84.000 encima, 32.000 de ancho en la cima), coronado por la ciudad de Brahmā (<em>Śātakaumbhī</em>, SB 5.16.28). Al norte de Ilāvṛta están las cordilleras <em>Nīla, Śveta y Śṛṅgavān</em>; al sur, <em>Niṣadha, Hemakūṭa e Himālaya</em>; al oeste y este, <em>Mālyavān y Gandhamādana</em>.</p>
  <table class="mini-tbl">
    <thead><tr><th><em>Varṣa</em></th><th>Posición (respecto a Sumeru)</th><th>Devoto principal</th><th>Forma del Señor</th><th>Cita</th></tr></thead>
    <tbody>
      <tr><td><strong>Ilāvṛta-varṣa</strong></td><td>Centro (alrededor de Sumeru)</td><td>Señor Śiva</td><td>Saṅkarṣaṇa</td><td><a href="https://vedabase.cc/es/sb/5/17/16/">SB 5.17.16</a></td></tr>
      <tr><td><strong>Bhadrāśva-varṣa</strong></td><td>Este (tras Gandhamādana)</td><td>Bhadraśravā</td><td>Hayaśīrṣa / Hayagrīva</td><td><a href="https://vedabase.cc/es/sb/5/18/1/">SB 5.18.1</a></td></tr>
      <tr><td><strong>Hari-varṣa</strong></td><td>Sur (tras Niṣadha)</td><td>Prahlāda Mahārāja</td><td>Nṛsiṁhadeva</td><td><a href="https://vedabase.cc/es/sb/5/18/7/">SB 5.18.7</a></td></tr>
      <tr><td><strong>Ketumāla-varṣa</strong></td><td>Oeste (tras Mālyavān)</td><td>Lakṣmīdevī y Saṁvatsara</td><td>Kāmadeva (Pradyumna)</td><td><a href="https://vedabase.cc/es/sb/5/18/15/">SB 5.18.15</a></td></tr>
      <tr><td><strong>Ramyaka-varṣa</strong></td><td>Norte (tras Nīla)</td><td>Vaivasvata Manu</td><td>Matsya</td><td><a href="https://vedabase.cc/es/sb/5/18/24/">SB 5.18.24</a></td></tr>
      <tr><td><strong>Hiraṇmaya-varṣa</strong></td><td>Norte (tras Śveta)</td><td>Aryamā</td><td>Kūrma</td><td><a href="https://vedabase.cc/es/sb/5/18/29/">SB 5.18.29</a></td></tr>
      <tr><td><strong>Uttarakuru-varṣa</strong></td><td>Extremo norte (tras Śṛṅgavān)</td><td>Bhūmi (madre Tierra)</td><td>Varāha</td><td><a href="https://vedabase.cc/es/sb/5/18/34/">SB 5.18.34</a></td></tr>
      <tr><td><strong>Kimpuruṣa-varṣa</strong></td><td>Sur (entre Hemakūṭa e Himālaya)</td><td>Hanumān</td><td>Śrī Rāmacandra</td><td><a href="https://vedabase.cc/es/sb/5/19/1/">SB 5.19.1</a></td></tr>
      <tr><td><strong>Bhārata-varṣa</strong></td><td>Extremo sur (al sur del Himālaya)</td><td>Nārada Muni y habitantes</td><td>Nara-Nārāyaṇa</td><td><a href="https://vedabase.cc/es/sb/5/19/9/">SB 5.19.9</a></td></tr>
    </tbody>
  </table>
  <figure class="svg-fig">
    {fig3}
    <figcaption><strong>Diagrama 8.</strong> Disposición de los nueve <em>varṣas</em> y las ocho cordilleras de Jambūdvīpa en torno al monte Sumeru.</figcaption>
  </figure>
  <div class="sub-label">Las siete islas concéntricas de Bhū-maṇḍala hasta Lokāloka (SB 5.1.32–33, 5.20)</div>
  <p>Cada isla dobla en anchura a la anterior y está rodeada por un océano de su misma anchura. Más allá del agua dulce se extiende una región habitada, la tierra dorada reflectante (<em>Kāñcanī-bhūmi</em>, SB 5.20.35) y la cordillera <strong>Lokāloka</strong> (límite de los rayos solares, SB 5.20.34, 5.20.37–38).</p>
  <table class="mini-tbl">
    <thead><tr><th>#</th><th>Isla (<em>dvīpa</em>)</th><th>Anchura (<em>yojanas</em>)</th><th>Océano que la rodea</th><th>Hijo de Priyavrata</th><th>Adoración a Viṣṇu vía</th></tr></thead>
    <tbody>
      <tr><td>1</td><td><strong>Jambūdvīpa</strong></td><td>100.000</td><td>Agua salada (<em>kṣāroda</em>)</td><td>Āgnīdhra</td><td>Formas directas de Nārāyaṇa</td></tr>
      <tr><td>2</td><td><strong>Plakṣadvīpa</strong></td><td>200.000</td><td>Jugo de caña (<em>ikṣu-rasoda</em>)</td><td>Idhmajihva</td><td>Sūrya (Sol) · SB 5.20.3–5</td></tr>
      <tr><td>3</td><td><strong>Śālmalīdvīpa</strong></td><td>400.000</td><td>Licor (<em>suroda</em>)</td><td>Yajñabāhu</td><td>Soma (Luna) · SB 5.20.7, 11</td></tr>
      <tr><td>4</td><td><strong>Kuśadvīpa</strong></td><td>800.000</td><td>Ghee (<em>ghṛtoda</em>)</td><td>Hiraṇyaretā</td><td>Agni (fuego) · SB 5.20.13, 16</td></tr>
      <tr><td>5</td><td><strong>Krauñcadvīpa</strong></td><td>1.600.000</td><td>Leche (<em>kṣīroda</em>)</td><td>Ghṛtapṛṣṭha</td><td>Varuṇa (agua) · SB 5.20.18, 22</td></tr>
      <tr><td>6</td><td><strong>Śākadvīpa</strong></td><td>3.200.000</td><td>Yogur (<em>dadhi-maṇḍoda</em>)</td><td>Medhātithi</td><td>Vāyu (aire) · SB 5.20.24, 27</td></tr>
      <tr><td>7</td><td><strong>Puṣkaradvīpa</strong></td><td>6.400.000</td><td>Agua dulce (<em>śuddhoda</em>)</td><td>Vītihotra</td><td>Brahmā · SB 5.20.29, 32</td></tr>
    </tbody>
  </table>
  <p class="takeaway"><strong>En una frase:</strong> Priyavrata dividió y gobernó las siete islas de Bhū-maṇḍala; Yudhiṣṭhira y Parīkṣit gobernaron Jambūdvīpa y sus <em>varṣas</em> por tributo (<em>balim</em>).</p>
</section>

<!-- Q14 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">14</span><h2 class="q-title">¿Esos otros <em>varṣas</em> e islas son «reinos sutiles invisibles en Kali-yuga»?</h2></div>
  <p>En sentido coloquial suele decirse así, pero conviene precisar dos matices técnicos y textuales:</p>
  <ul>
    <li><strong>No son reinos mentales ni fantasmales:</strong> en el <em>Bhāgavatam</em> se llaman <strong><em>bhaumāni svarga-padāni</em></strong> («lugares celestiales en la Tierra», SB 5.17.11). En esos ocho <em>varṣas</em>, los habitantes tienen cuerpos reales muy refinados, viven <strong>10.000 años</strong> con la fuerza de diez mil elefantes, en jardines y lagos llenos de flores, y conciben un solo hijo al final de su vida (SB 5.17.12–13). En islas exteriores como Plakṣadvīpa viven 1.000 años (SB 5.20.3–4).</li>
    <li><strong>Honestidad textual sobre «invisibles en Kali-yuga»:</strong> ningún verso del <em>Śrīmad-Bhāgavatam</em> dice literalmente «los Pāṇḍavas gobernaban dimensiones sutiles cerradas en Kali-yuga». Esa fórmula es una síntesis interpretativa moderna (por ejemplo, de Sadāpūta dāsa). Lo que sí dice textualmente el <em>Bhāgavatam</em> son cuatro hechos concretos: (1) Yudhiṣṭhira y Parīkṣit gobernaron Jambūdvīpa (SB 1.12.5, 1.16.12); (2) los otros ocho <em>varṣas</em> son <em>bhauma-svarga</em> (SB 5.17.11–12); (3) hasta Parīkṣit existía comunicación interplanetaria y los semidioses se volvían visibles en sus sacrificios (SB 1.16.3, 1.19.18), y a planos superiores «no se permite ninguna entrada forzosa» (SB 1.12.5, significado); (4) con Kali-yuga la humanidad pierde cualificación (SB 1.15.45, 1.1.10).</li>
    <li><strong>Tensión real entre el Canto 1 y el Canto 5:</strong> en el Canto 1 (escrito en la India hacia 1962–1965), Śrīla Prabhupāda traduce <em>jambū-dvīpa</em> como «el globo o planeta en el que residimos» (SB 1.12.5) y en SB 1.16.12 llama a los <em>varṣas</em> «continentes en el contexto geográfico moderno» (relacionando <em>Ilāvṛta</em> con el Mediterráneo y <em>Kimpuruṣa</em> con Nepal, Bután, Tíbet y China). En el Canto 5 (1975) sigue las medidas puránicas de 100.000 <em>yojanas</em>. La hipótesis de «proyección entre escalas» busca conciliar ambos registros, aunque ni el <em>Bhāgavatam</em> ni Prabhupāda formulan esa teoría explícitamente.</li>
  </ul>
  <div class="quote-inline">«Allí no se permite ninguna entrada forzosa. Los insignificantes científicos e ingenieros materiales que han descubierto vehículos para viajar unos pocos miles de kilómetros por el espacio exterior no serán admitidos. Ese no es el modo de llegar a los planetas superiores. Uno debe cualificarse para entrar en tales planetas dichosos mediante el sacrificio y el servicio.»<span class="cite">SB 1.12.5, significado · <a href="https://vedabase.cc/es/sb/1/12/5/">vedabase.cc/es/sb/1/12/5/</a></span></div>
  <p class="takeaway"><strong>En una frase:</strong> son reinos reales de un plano más elevado (<em>bhauma-svarga</em>), no mentales; decir que se volvieron «invisibles en Kali-yuga» es una síntesis interpretativa, no una cita literal.</p>
</section>

<!-- Q15 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">15</span><h2 class="q-title">¿Cómo podía gobernar Mahārāja Parīkṣit esos planos si parecía un ser terrenal?</h2></div>
  <ul>
    <li><strong>No era un «ser inferior»:</strong> en la visión védica, el rango no depende de la longevidad ni del lujo, sino de la conciencia de Kṛṣṇa. Sūta Gosvāmī lo llama <strong><em>mahā-bhāgavata</em></strong> (devoto puro de primera clase, SB 1.16.1). Los propios semidioses acudían y se hacían visibles en sus sacrificios (SB 1.16.3) y arrojaron flores y tocaron tambores celestiales cuando se sentó a ayunar hasta la muerte (SB 1.19.18).</li>
    <li><strong>Toda Jambūdvīpa pertenece a <em>Bhūrloka</em>:</strong> los ocho <em>varṣas</em> se llaman <em>bhauma-svarga</em> («cielos en la Tierra», SB 5.17.11) porque están en el plano medio, no en Svargaloka. Al regirlos, Yudhiṣṭhira y Parīkṣit seguían el papel de emperadores (<em>samrāṭ</em>) del plano terrestre, como Priyavrata, Āgnīdhra o Pṛthu.</li>
    <li><strong>Soberanía por tributo simbólico (<em>balim</em>):</strong> en su clase sobre SB 1.16.12 (<a href="https://vedabase.cc/transcripts/740109sbla/">740109sbla</a>, 9 de enero de 1974), Prabhupāda explica que el emperador no reemplazaba a los reyes locales ni administraba cada país como un Estado moderno: confirmaba que siguieran el <em>dharma</em> y exigía un tributo simbólico de reconocimiento.</li>
    <li><strong>Valor único de Bhārata-varṣa:</strong> incluso los semidioses envidian nacer como seres humanos en Bhārata-varṣa porque es el <em>karma-kṣetra</em> donde el contraste de las tres modalidades despierta el deseo de liberación y facilita el <em>bhakti-yoga</em> (SB 5.19.19–21).</li>
  </ul>
  <p class="takeaway"><strong>En una frase:</strong> Parīkṣit no era un mortal débil mandando sobre seres superiores, sino un <em>mahā-bhāgavata</em> honrado por los propios semidioses que ejercía soberanía por tributo sobre <em>Bhūrloka</em>.</p>
</section>

<!-- Q16 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">16</span><h2 class="q-title">¿Por qué la brújula siempre apunta al norte? ¿Qué dicen los <em>Vedas</em> y tratados sánscritos sobre el magnetismo?</h2></div>
  <p><strong>Ni los <em>Vedas</em>, ni el <em>Śrīmad-Bhāgavatam</em>, ni los <em>Purāṇas</em> ni el <em>Sūrya-siddhānta</em> explican por qué una aguja magnética apunta al norte.</strong> Atribuir a las escrituras que «la brújula apunta al monte Meru» es especulación moderna.</p>
  <ul>
    <li><strong>El imán (<em>ākarṣa</em>) en el <em>Bhāgavatam</em>:</strong> el texto usa la atracción entre el hierro y el imán como hecho natural conocido para ilustrar que todo movimiento responde a una fuerza superior, la voluntad de Kṛṣṇa (SB 4.11.17, 5.18.38 y 7.5.14).</li>
    <li><strong>Tratados sánscritos clásicos:</strong> la <em>Suśruta-saṁhitā</em> y obras alquímicas como el <em>Rasaratna-samuccaya</em> llaman al imán <em>ayaskānta</em> («amante del hierro»), <em>cumbaka</em> («el que atrae/besa») o <em>kāntaloha</em>, y distinguen cinco tipos según su fuerza (<em>bhramaka, cumbaka, karṣaka, drāvaka y romakānta</em>). El <em>Yuktikalpataru</em> (s. XI) desaconseja clavos de hierro en barcos oceánicos por temor a rocas magnéticas marinas. Y el <em>matsya-yantra</em> (pez de hierro imantado en aceite) aparece en crónicas medievales de navegación india (como el <em>Kanz al-Tujjār</em>, s. XIII); en los <em>Purāṇas</em> ese nombre designa un diagrama sagrado de <em>Vāstu</em>, no una brújula.</li>
    <li><strong>Qué dijo Śrīla Prabhupāda sobre la brújula:</strong> el 3 de julio de 1977 en Vṛndāvana (<a href="https://vedabase.cc/transcripts/770703dcvrn/">770703dcvrn</a>), cuando Tamāla Kṛṣṇa planteó que los aviones siguen su brújula hacia el oeste o el este, Prabhupāda no negó el instrumento: respondió que funciona dentro de nuestro ámbito condicionado, pero bajo un control superior.</li>
  </ul>
  <div class="quote-inline">«Mi querido Dhruva, la Suprema Personalidad de Dios está libre de la contaminación de las modalidades materiales de la naturaleza. Él es la causa remota de la creación de esta manifestación cósmica material, pues da el impulso que produce muchas otras causas y efectos, haciendo que todo el universo se mueva, como un hierro movido por la fuerza intrínseca de un imán.»<span class="cite">SB 4.11.17 · <a href="https://vedabase.cc/es/sb/4/11/17/">vedabase.cc/es/sb/4/11/17/</a></span></div>
  <div class="quote-inline">Tamāla Kṛṣṇa: «So something's wrong with their instrument. When they fly from Los Angeles and their compass...»<br>Śrīla Prabhupāda: «Nothing is wrong. From their estimate it is all right. But there is superior power.»<span class="cite">Conversación en Vṛndāvana, 3 de julio de 1977 · <a href="https://vedabase.cc/transcripts/770703dcvrn/">770703dcvrn</a></span></div>
  <p class="takeaway"><strong>En una frase:</strong> los <em>Vedas</em> usan el imán para enseñar que Kṛṣṇa mueve la materia, no para explicar la brújula; Prabhupāda aceptó que el instrumento sirve dentro de nuestro límite.</p>
</section>

<!-- Q17 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">17</span><h2 class="q-title">¿Qué hay al norte de <em>bhū-gola</em>? ¿Su Polo Norte es magnético? ¿Cómo se entiende su magnetismo?</h2></div>
  <ul>
    <li><strong>En <em>Jambūdvīpa</em> (Canto 5):</strong> al norte de Bhārata-varṣa se suceden Himālaya, Kimpuruṣa-varṣa, Hemakūṭa, Hari-varṣa, Niṣadha e Ilāvṛta-varṣa con el monte dorado <strong>Sumeru</strong>; más al norte, Nīla, Ramyaka, Śveta, Hiraṇmaya, Śṛṅgavān y Uttarakuru (SB 5.16.7–9). En el cielo, sobre ese eje, brilla <strong>Dhruvaloka</strong> (SB 5.23.2).</li>
    <li><strong>En el <em>Sūrya-siddhānta</em> (cap. 12–13):</strong> hablando de la esfera terrestre (<em>bhū-gola</em>), el Polo Norte (llamado allí <em>Meru</em>) es el extremo geométrico del eje que apunta directamente bajo la estrella polar (<em>Dhruva</em>); el Polo Sur es <em>Baḍavānala</em>. <strong>Ningún texto védico lo define como un polo magnético.</strong></li>
    <li><strong>Cómo se entiende el magnetismo de <em>bhū-gola</em>:</strong> en dos planos que no chocan. En el plano físico (el <em>cómo</em>), el campo magnético terrestre es un fenómeno real de <em>prakṛti</em> alineado aproximadamente con el eje norte–sur (coherente con el <em>«Nothing is wrong»</em> de Prabhupāda). En el plano causal védico (el <em>por qué último</em>), toda atracción natural (<em>ākarṣa</em>, SB 4.11.17, 7.5.14) está sostenida por la energía de Kṛṣṇa.</li>
  </ul>
  <p class="takeaway"><strong>En una frase:</strong> el Polo Norte védico de <em>bhū-gola</em> es celeste (eje hacia Dhruva), no magnético; el magnetismo medible es una propiedad física de <em>prakṛti</em> sostenida por Kṛṣṇa.</p>
</section>

<!-- Q18 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">18</span><h2 class="q-title">Si la brújula apunta al norte, ¿por qué no apunta a Meru? ¿Y por qué aun así nos sirve?</h2></div>
  <ul>
    <li><strong>El polo magnético se mueve; Meru es fijo:</strong> la aguja no señala el Polo Norte geográfico/celeste (el eje fijo), sino el <strong>polo norte magnético</strong>, que hoy está desplazado cientos de kilómetros y ha avanzado más de 2.000 km desde Canadá hacia Siberia en el último siglo (~40–50 km al año).</li>
    <li><strong>Meru es de oro, no un imán:</strong> el <em>Bhāgavatam</em> describe Sumeru hecho de oro puro (SB 5.16.7), que no es magnético. Además, basta acercar un imán pequeño a una brújula para desviarla: la aguja obedece al campo magnético local de <em>bhū-gola</em>.</li>
    <li><strong>Por qué sigue sirviendo en la práctica:</strong> en latitudes medias y bajas el desvío (<em>declinación magnética</em>) es pequeño (en España hoy oscila entre 0° y 2°), de modo que basta para orientarse a pie. En barcos y aviones se corrige mediante cartas que se actualizan cada pocos años. Cerca de los polos geográficos, la brújula <strong>deja de ser fiable</strong> y puede señalar hacia el este, el oeste o el sur; allí se emplean giróscopos y GPS.</li>
  </ul>
  <figure class="svg-fig">
    {fig9}
    <figcaption><strong>Diagrama 9.</strong> Diferencia entre el eje celeste fijo (Meru / Dhruva), el polo magnético móvil de <em>bhū-gola</em> y el mito europeo de <em>Rupes Nigra</em>.</figcaption>
  </figure>
  <p class="takeaway"><strong>En una frase:</strong> la brújula sigue el campo magnético móvil de <em>bhū-gola</em> (no a Meru), y nos sirve porque su declinación es pequeña lejos de los polos.</p>
</section>

<!-- Q19 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">19</span><h2 class="q-title">¿Se mueve Dhruvaloka? ¿Existe <em>Rupes Nigra</em> en el concepto védico?</h2></div>
  <ul>
    <li><strong>Dhruvaloka no se mueve:</strong> la propia palabra sánscrita <em>dhruva</em> significa «fijo, inamovible». En SB 5.23.2 se la describe como el pivote central fijo alrededor del cual giran el Sol, la Luna, los planetas y las estrellas, impulsados por el tiempo (<em>kāla</em>) como bueyes atados a un poste central de trilla (SB 5.23.3). En astronomía observacional, la estrella visible Polaris sí se aleja lentamente del polo celeste norte a lo largo de milenios por la precesión de los equinoccios, pero en el <em>Bhāgavatam</em> Dhruvaloka permanece fija durante todo el <em>kalpa</em>.</li>
    <li><strong><em>Rupes Nigra</em> no existe en los <em>Vedas</em>:</strong> esa «Roca Negra» magnética en el Polo Norte proviene exclusivamente de la cartografía europea medieval y renacentista (el relato <em>Inventio Fortunata</em> del siglo XIV y los mapas árticos de Gerardus Mercator de 1569 y 1595). En internet suele confundirse con el monte Sumeru por un parecido visual superficial, pero Sumeru es de oro puro (SB 5.16.7) y ningún texto sánscrito lo describe como una roca negra ni como un imán.</li>
  </ul>
  <div class="quote-inline">«Establecida por la suprema voluntad de la Suprema Personalidad de Dios, la Estrella Polar, el planeta de Mahārāja Dhruva, brilla constantemente como pivote central en torno al que giran todas las estrellas y planetas. El muy poderoso factor tiempo, que es invisible y jamás duerme, hace que esos astros giren sin cesar en torno a ella.»<span class="cite">SB 5.23.2 · <a href="https://vedabase.cc/es/sb/5/23/2/">vedabase.cc/es/sb/5/23/2/</a></span></div>
  <p class="takeaway"><strong>En una frase:</strong> Dhruvaloka es el pivote inmóvil del <em>Bhāgavatam</em>, y <em>Rupes Nigra</em> es una leyenda cartográfica europea del siglo XVI ajena a los <em>Vedas</em>.</p>
</section>

<!-- Q20 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">20</span><h2 class="q-title">Análisis crítico: ¿se sostiene el ensayo <em>Sailing to Jambūdvīpa</em> (<em>iskcon-truth.com</em>)?</h2></div>
  <p>En <em>Sailing to Jambūdvīpa</em> (Parte 1, 2015), Māyeśvara dāsa defiende que el <em>Bhāgavatam</em> avala la Tierra plana moderna y que el resto de Bhārata-varṣa y Jambūdvīpa serían alcanzables en barco. Se le pueden conceder dos puntos: en el Canto 5 Bhū-maṇḍala es un disco plano circular, y dibujar una esfera azul flotando sobre el océano salado (como en una animación de <em>Vedic Cosmos</em>) es una solución gráfica discutible. Pero el resto de su tesis cae por <strong>siete fallos concretos</strong>:</p>
  <ol style="margin:0.8mm 0 2mm 0;padding-left:5mm;font-size:9.3pt;line-height:1.36;">
    <li style="margin-bottom:1.1mm;"><strong>Autorrefutación con el <em>Golādhyāya</em>:</strong> cita el significado de Prabhupāda en CC Antya 2.10, que remite al <em>Siddhānta-śiromaṇi</em>, cap. 1 (<em>Golādhyāya</em>). Esa palabra significa «Capítulo sobre la Esfera»: la misma obra que prueba los nueve <em>khaṇḍas</em> enseña que nuestra Tierra es una esfera sostenida por <em>ākarṣaṇa-śakti</em> y refuta la apariencia plana por su gran circunferencia.</li>
    <li style="margin-bottom:1.1mm;"><strong>Omisiones selectivas de Śrīla Prabhupāda:</strong> oculta que en el palabra por palabra de SB 1.12.5 Prabhupāda define <em>jambū-dvīpa</em> como «el globo o planeta en el que residimos», que en SB 1.16.12 llama «continentes» a los <em>varṣas</em>, que en la propia conversación de 1977 dice <em>«No, about this earth globe»</em>, y que el 5 de julio de 1977 (<em>770705dcvrn</em>) rechazó tanto la etiqueta «plana» como «redonda» en favor de <em>acintya</em>.</li>
    <li style="margin-bottom:1.1mm;"><strong>Incompatibilidad con el terraplanismo de 2015:</strong> internet pone el Ártico en el centro y un Sol diminuto (~50 km) a ~5.000 km de altura. El <em>Bhāgavatam</em> pone a Sumeru en el centro de Ilāvṛta-varṣa, a Bhārata-varṣa en el borde sur, y una órbita solar de <strong>95.100.000 <em>yojanas</em></strong> sobre Mānasottara (SB 5.21.7).</li>
    <li style="margin-bottom:1.1mm;"><strong>Pruebas observables sin la NASA:</strong> la esfericidad se midió dos mil años antes de la NASA. Dos polos celestes con giro opuesto (antihorario en el norte, horario en el sur), ocasos reales a 0°, sol de medianoche antártico en diciembre y vuelos directos como Sídney–Santiago (~12,5 h) refutan un disco plano único.</li>
    <li style="margin-bottom:1.1mm;"><strong>El «viaje en barco» se contradice solo:</strong> el propio pasaje del <em>Mārkaṇḍeya Purāṇa</em> que el autor cita llama a las nueve divisiones «mutuamente inaccesibles» (y él mismo confiesa no saber cómo encajarlo). Además, no existen Himalayas físicos de 129.000 km bloqueando los vuelos actuales sobre el Everest de 8,85 km.</li>
    <li style="margin-bottom:1.1mm;"><strong>Mal uso del peregrinaje de los Pāṇḍavas (<em>Vana Parva</em>):</strong> el autor admite que los Pāṇḍavas eran seres extraordinarios guiados por Lomaśa Muni y que Arjuna viajaba incluso a Indraloka; su viaje no prueba que hoy podamos navegar hacia esos <em>varṣas</em> en barco ordinario.</li>
    <li style="margin-bottom:1.1mm;"><strong>Lectura forzada de 1977 sobre Varāhadeva:</strong> en ese diálogo solo se aclaró qué levantó Varāha en SB 3.13.41 (<em>Bhū-maṇḍala</em> / <em>Bhūmi</em>), sin avalar nunca el terraplanismo de internet.</li>
  </ol>
  <figure class="svg-fig">
    {fig10}
    <figcaption><strong>Diagrama 10.</strong> Contraste entre <em>Sailing to Jambūdvīpa</em> (terraplanismo 2015), la astronomía india clásica y el <em>Śrīmad-Bhāgavatam</em>.</figcaption>
  </figure>
  <p class="takeaway"><strong>En una frase:</strong> reducir Bhū-maṇḍala a un disco plano navegable en barco contradice a la vez la observación más básica, el <em>Golādhyāya</em> y el propio Quinto Canto.</p>
</section>

<footer class="footer-note">
  <strong>Fuentes verificadas:</strong> todas las citas escriturales proceden literalmente de las ediciones en español en <a href="https://vedabase.cc/es/">vedabase.cc/es</a> (<em>BG 15.13; CC Antya 2.10; SB 1.1.10, 1.12.5, 1.15.45, 1.16.1, 1.16.3, 1.16.12, 1.19.18, 3.13.34, 4.11.17, 5.1.31–33, 5.4.9, 5.16.1, 5.16.4–10, 5.16.28, 5.17.9, 5.17.11–14, 5.17.16, 5.18.1, 5.18.7, 5.18.15, 5.18.24, 5.18.29, 5.18.34, 5.18.38, 5.19.1, 5.19.9, 5.19.16–21, 5.20.2–38, 5.21.4, 5.21.7–9, 5.21.12, 5.22.2, 5.23.1–3, 5.24.7, 5.25.1–2, 7.5.14</em>) y de las transcripciones en <a href="https://vedabase.cc/transcripts/740109sbla/">740109sbla</a>, <a href="https://vedabase.cc/transcripts/770703dcvrn/">770703dcvrn</a> y <a href="https://vedabase.cc/transcripts/770705dcvrn/">770705dcvrn</a>. Composición en EB Garamond.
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
